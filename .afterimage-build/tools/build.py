"""Resumable batch builder: compile -> generate_preset (MCP) -> describe_preset
(MCP) -> field-level readback comparison -> wire-type scan.

Results: results/<safe key>.json ; specs: specs/<safe key>.json ;
MCP describe text: evidence/readback/<safe key>.txt
Usage: python build.py [--force] [--only KEY_PREFIX ...]
"""
from __future__ import annotations

import json
import math
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import os  # noqa: E402
_ROOT = Path(__file__).resolve().parents[1] / "serum_root"
os.environ.update(SERUM_PRESETS_PATH=str(_ROOT / "Presets" / "User"), SERUM_TABLES_PATH=str(_ROOT / "Tables"),
                  SERUM_SAMPLES_PATH=str(_ROOT / "Samples"))
from common import WS  # noqa: E402
from compile import SCRAPPED, compile_rec, inventory  # noqa: E402
from mcpclient import SERUM_ROOT, SerumMCP  # noqa: E402
from serum_mcp.generation.spec import PresetSpec  # noqa: E402
from serum_mcp.preset import schema  # noqa: E402
from serum_mcp.preset.introspect import extract_spec  # noqa: E402
from serum_mcp.preset.packer import unpack_file  # noqa: E402
from serum_mcp.preset.safety import scan_wire_types  # noqa: E402

RES = WS / "results"
SPECS = WS / "specs"
RB = WS / "evidence" / "readback"
for d in (RES, SPECS, RB):
    d.mkdir(parents=True, exist_ok=True)
SEED_INFO = WS / "results" / "_seed.json"


def fkey(k: str) -> str:
    return k.replace(":", "__")


def close(a, b) -> bool:
    if isinstance(a, bool) or isinstance(b, bool):
        return bool(a) == bool(b)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(float(a), float(b), rel_tol=1e-6, abs_tol=1e-6)
    return a == b


SOURCE_KEYS = {"sample_playback_source", "granular_source", "spectral_source", "custom_harmonics", "sample_source"}


def compare(sent: dict, rb: dict, raw: dict) -> list[str]:
    """Compare every field the recipe set against the native readback."""
    diffs = []

    def cmp(path, s, r):
        if not close(s, r):
            diffs.append(f"{path}: sent {s!r} read {r!r}")

    for i, o in enumerate(sent["oscillators"]):
        ro = rb["oscillators"][i]
        for k, v in o.items():
            if k in SOURCE_KEYS:
                continue
            if k == "sample_center_pan":
                continue  # copy-time option; checked via copied-file identity below
            if k == "wavetable" and (o.get("custom_harmonics") or o.get("multisample_source")):
                continue
            if not o.get("enabled", True) and k != "enabled":
                continue
            if i == 3 and k in ("octave", "semitone", "fine", "unison", "detune", "table_position"):
                continue
            cmp(f"osc{i}.{k}", v, ro.get(k))
        if o.get("custom_harmonics"):
            wt = ro.get("wavetable") or ""
            if not (Path(os.environ["SERUM_TABLES_PATH"]) / wt).is_file():
                diffs.append(f"osc{i}.custom_harmonics: table file missing ({wt})")
        for k in ("sample_playback_source", "granular_source", "spectral_source"):
            if o.get(k):
                ref = ro.get(k) or ""
                if not Path(ref).is_file():
                    diffs.append(f"osc{i}.{k}: referenced sample missing ({ref})")
                elif k == "sample_playback_source" and o.get("sample_center_pan") is False:
                    if Path(ref).read_bytes() != Path(o[k]).read_bytes():
                        diffs.append(f"osc{i}: sample_center_pan=false but copied file differs from source")
    for i, f in enumerate(sent["filters"]):
        rf = rb["filters"][i]
        for k, v in f.items():
            if not f.get("enabled", True) and k != "enabled":
                continue
            if k == "type":
                v = schema.SIMPLE_FILTER_TYPES.get(v, v)
                r = schema.SIMPLE_FILTER_TYPES.get(rf.get(k), rf.get(k))
                cmp(f"filter{i}.type", v, r)
                continue
            if k == "output_routing" and v == "parallel" and rf.get(k) in (None, "parallel"):
                continue
            cmp(f"filter{i}.{k}", v, rf.get(k))
    for i, e in enumerate(sent["envelopes"]):
        for k, v in e.items():
            cmp(f"env{i}.{k}", v, rb["envelopes"][i].get(k))
    for i, l in enumerate(sent["lfos"]):
        rl = rb["lfos"][i]
        for k, v in l.items():
            if k == "curve":
                rc = rl.get("curve") or []
                if len(rc) != len(v):
                    diffs.append(f"lfo{i}.curve: {len(v)} points sent, {len(rc)} read")
                    continue
                for j, (p, q) in enumerate(zip(v, rc)):
                    for kk in ("x", "y", "tension"):
                        cmp(f"lfo{i}.curve[{j}].{kk}", p[kk], q[kk])
                continue
            cmp(f"lfo{i}.{k}", v, rl.get(k))
        # explicit beat-sync flag must be present natively
        raw_l = raw.get(f"LFO{i}", {}).get("plainParams", {})
        if "beat_sync" in l and "kParamBeatSync" not in raw_l:
            diffs.append(f"lfo{i}: kParamBeatSync not written explicitly")
    for i, m in enumerate(sent["macros"]):
        rm = rb["macros"][i]
        cmp(f"macro{i}.name", m["name"], rm.get("name"))
        cmp(f"macro{i}.value", m["value"], rm.get("value"))
    rfx = rb["fx_chain"]
    if len(rfx) != len(sent["fx_chain"]):
        diffs.append(f"fx count sent {len(sent['fx_chain'])} read {len(rfx)}")
    else:
        racks = {}
        for i, (f, r) in enumerate(zip(sent["fx_chain"], rfx)):
            cmp(f"fx{i}.type", f["type"], r["type"])
            cmp(f"fx{i}.rack", f.get("rack", 0), r.get("rack", 0))
            pos = racks.get(f.get("rack", 0), 0)
            racks[f.get("rack", 0)] = pos + 1
            unit = raw[f"FXRack{f.get('rack', 0)}"]["FX"][pos]
            pp = unit[f["type"]]["plainParams"]
            has_wet = "kParamWet" in schema.FX_PARAMS[f["type"]]
            if has_wet:
                if f["wet"] == 100.0:
                    if "kParamWet" in pp:
                        diffs.append(f"fx{i}: kParamWet written for a 100%/no-wet unit")
                else:
                    cmp(f"fx{i}.wet", f["wet"], pp.get("kParamWet"))
            for k, v in f["params"].items():
                rv = pp.get(k)
                if isinstance(v, bool):
                    if rv is None:
                        diffs.append(f"fx{i}.{k}: Boolean not written")
                    elif float(rv) != (1.0 if v else 0.0):
                        diffs.append(f"fx{i}.{k}: sent {v} read {rv!r}")
                else:
                    cmp(f"fx{i}.{k}", v, rv)
    rroutes = rb["mod_routes"]
    if len(rroutes) != len(sent["mod_routes"]):
        diffs.append(f"route count sent {len(sent['mod_routes'])} read {len(rroutes)}")
    else:
        for i, (s, r) in enumerate(zip(sent["mod_routes"], rroutes)):
            for k in ("source", "destination", "amount", "bipolar", "aux_source", "aux_inverted"):
                sv = s.get(k)
                rv = r.get(k)
                if k == "aux_source" and not sv and not rv:
                    continue
                cmp(f"route{i}.{k}", sv, rv)
    rg = rb["global"]
    for k, v in sent["global"].items():
        cmp(f"global.{k}", v, rg.get(k))
    if sent.get("arp"):
        ra = rb.get("arp") or {}
        a = sent["arp"]
        for k, v in a.items():
            if k == "pattern":
                # Compare against the stored ArpClip0 notes: introspection re-rounds
                # lengths to an inferred grid, but the file keeps exact beat values.
                sb = a.get("pattern_step_beats", 0.25)
                rp = sorted((raw.get("ArpClip0", {}).get("clip") or {}).get("notes") or [],
                            key=lambda n: n.get("timeStamp", 0.0))
                sp = sorted(v, key=lambda n: n["step"])
                if len(rp) != len(sp):
                    diffs.append(f"arp.pattern {len(sp)} events sent, {len(rp)} stored")
                else:
                    for j, (p, q) in enumerate(zip(sp, rp)):
                        cmp(f"arp.pattern[{j}].onset_beats", p["step"] * sb, q.get("timeStamp", 0.0))
                        cmp(f"arp.pattern[{j}].note_offset", p["note_offset"], q.get("noteNum"))
                        cmp(f"arp.pattern[{j}].length_beats", p["length_steps"] * sb, q.get("length"))
                continue
            if k == "pattern_step_beats":
                continue  # grid is re-inferred on read; events are compared in beats above
            if k == "shape":
                v = schema.SIMPLE_ARP_SHAPES.get(v, "Pattern" if v == "pattern" else v)
                r = ra.get(k)
                r = schema.SIMPLE_ARP_SHAPES.get(r, "Pattern" if r == "pattern" else r)
                cmp("arp.shape", v, r)
                continue
            if k == "enabled" and v is False and not ra:
                continue
            cmp(f"arp.{k}", v, ra.get(k))
    return diffs


def ensure_seed(mcp: SerumMCP) -> str:
    """Seed for SOURCE_WAV. The stock custom_harmonics route was tried first
    (evidence/seed_stock_attempt.json): it renders at about -57 dBFS because
    the generator anchors level to harmonic 1, which the stock recipe leaves at
    zero. The book allows a verified equivalent audio fixture, so the same
    partials are rendered as PCM by tools/make_seed.py and verified here."""
    wav = str(WS / "seed" / "Afterimage Seed - Harmonic 9-18-27.wav")
    ok, an = mcp.call("analyze_sample_file", {"path": wav})
    if not ok:
        raise RuntimeError(an)
    a = json.loads(an)
    good = a["peak_dbfs"] > -12 and a["rms_dbfs"] > -24 and 1.0 <= a["duration_seconds"] <= 4.0
    SEED_INFO.write_text(json.dumps({"path": wav, "analysis": a, "accepted": good}, indent=1))
    if not good:
        raise RuntimeError(f"seed rejected: {a}")
    return wav


def run(keys=None, force=False):
    targets, dups = inventory()
    assert not dups, dups
    mcp = SerumMCP()
    seed = None
    done = 0
    try:
        for t in targets:
            k = t["key"]
            if keys and not any(k.startswith(p) for p in keys):
                continue
            out = RES / f"{fkey(k)}.json"
            if out.exists() and not force:
                prev = json.loads(out.read_text())
                if prev.get("readback") == "Pass" or prev.get("status") == "Scrapped":
                    continue
            res = {k2: v for k2, v in t.items() if k2 != "rec"}
            if k in SCRAPPED:
                res.update(status="Scrapped", generation="Not applicable", readback="Not applicable")
                out.write_text(json.dumps(res, indent=1))
                continue
            try:
                if t["book"] == "RES" and seed is None:
                    seed = ensure_seed(mcp)
                spec, notes = compile_rec(t["rec"], t["final_name"], seed)
                res["compile_notes"] = notes + t.get("special_notes", [])
                PresetSpec.model_validate(spec)  # local schema check before the tool call
                SPECS.joinpath(f"{fkey(k)}.json").write_text(json.dumps(spec, indent=1))
                sub = f"{t['bank']}/{t['folder']}"
                ok, gout = mcp.call("generate_preset", {"spec": spec, "subfolder": sub})
                res["generator_output"] = gout
                if not ok:
                    res.update(status="Fail", generation="Fail", readback="Not applicable", error=gout[:2000])
                    out.write_text(json.dumps(res, indent=1))
                    print("GEN FAIL", k, gout[:300])
                    continue
                path = gout.splitlines()[0]
                res["staging_path"] = path
                res["dependencies"] = [l.strip()[2:] for l in gout.splitlines()[1:] if l.strip().startswith("- ")]
                res["generation"] = "Pass"
                okd, desc = mcp.call("describe_preset", {"preset_path": path})
                RB.joinpath(f"{fkey(k)}.txt").write_text(desc)
                pre = unpack_file(path)
                rb = extract_spec(pre.data).model_dump(by_alias=True)
                diffs = compare(spec, rb, pre.data)
                wire = [str(x) for x in scan_wire_types(pre.data)]
                meta_ok = pre.metadata.get("presetName") == t["final_name"] and Path(path).stem == t["final_name"]
                if not meta_ok:
                    diffs.append(f"name mismatch: meta={pre.metadata.get('presetName')!r} file={Path(path).stem!r}")
                res["readback_diffs"] = diffs
                res["wire_type_issues"] = wire
                res["describe_ok"] = okd
                res["readback"] = "Pass" if (okd and not diffs and not wire) else "Fail"
                res["status"] = "Built" if res["readback"] == "Pass" else "Fail"
                if res["readback"] != "Pass":
                    print("RB FAIL", k, diffs[:6], wire[:3])
            except Exception as e:  # keep going: one failure blocks only itself
                res.update(status="Fail", generation=res.get("generation", "Fail"), readback="Fail",
                           error=f"{type(e).__name__}: {e}", trace=traceback.format_exc()[-3000:])
                print("ERROR", k, type(e).__name__, str(e)[:300])
            out.write_text(json.dumps(res, indent=1, default=str))
            done += 1
    finally:
        mcp.close()
    return done


if __name__ == "__main__":
    args = sys.argv[1:]
    force = "--force" in args
    keys = [a for a in args if not a.startswith("--")]
    n = run(keys or None, force)
    print("processed", n)
