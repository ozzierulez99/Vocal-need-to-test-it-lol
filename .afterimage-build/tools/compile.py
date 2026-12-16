"""Build the full 322-target inventory and compile each target to a
PresetSpec-shaped dict for serum-mcp's generate_preset tool.

Scope decision (user, 2026-12-16): ship only presets that work with no
manual input. Targets that need hand work in Serum, downloads from
unreachable hosts, or audio printing are recorded as Scrapped with the
reason, not built into the pack."""
from __future__ import annotations

import copy
import json
import re

from common import WS, safe_name
import parse_b
import parse_goated
import parse_res

FIXTURE_ENV = {"attack": 0.0005, "hold": 0.0, "decay": 1.0, "sustain": 1.0, "release": 0.015}
OSC_FIELDS = {
    "enabled", "octave", "semitone", "fine", "volume", "pan", "unison", "detune", "wavetable", "custom_harmonics",
    "sample_source", "sample_playback_source", "sample_center_pan", "sample_loop", "sample_loop_start",
    "sample_loop_end", "sample_loop_crossfade", "sample_frames", "table_position", "warp_amount", "warp_mode",
    "granular_source", "granular_density", "granular_grain_length", "granular_random_pitch", "granular_random_pan",
    "granular_random_grain_length", "granular_random_offset", "granular_loop", "granular_jump_start",
    "granular_reverse", "granular_length_key_track", "granular_max_grains", "granular_random_window_amount",
    "granular_random_window_skew", "spectral_source", "spectral_warp_freq_lo", "spectral_warp_freq_hi",
    "spectral_filter_shift", "spectral_filter_wet", "multisample_source", "multisample_env_attack",
    "multisample_env_decay", "multisample_env_release", "warp_amount2", "warp_mode2", "warp_var2", "noise_type",
    "sub_shape", "filter_routing", "filter_balance", "fx_bus1_send", "fx_bus2_send",
}
FILTER_FIELDS = {"enabled", "type", "cutoff", "resonance", "drive", "stereo", "var", "key_track", "wet", "level_out",
                 "output_routing", "fx_bus1_send", "fx_bus2_send"}
LFO_FIELDS = {"rate", "mode", "beat_sync", "delay", "rise", "smooth", "shape", "mono", "swing", "dotted", "triplets",
              "rate10x"}
GLOBAL_FIELDS = {"master_volume", "mono", "portamento_time", "poly_count", "limit_same_note_polyphony",
                 "bend_range_up", "bend_range_down", "legato", "porta_always", "porta_scaled", "portamento_curve",
                 "transpose", "voice_priority", "note_latch"}
ARP_FIELDS = {"enabled", "shape", "rate", "gate", "dotted", "triplets", "transpose_shift", "transpose_shape",
              "pattern_step_beats", "chance", "offset", "thru", "retrig_rate", "first_note_retrig", "note_retrig"}
SLOT_NAMES = {"A": 0, "B": 1, "C": 2, "Noise": 3, "Sub": 4}
SEED_PLACEHOLDER = "SOURCE_WAV"

SCRAPPED = {
    "GOA:p87": "Manual build: needs Held-note.wav/Contact.wav printed from Thumbprint in Serum and a manual "
               "granular scan setup in the Serum UI (no renderer or Serum UI available). Scrapped per user: no manual input.",
    "OBJ:I03": "Needs the original CC0 WAV 'Cracking ice #1' (BigSoundBank #2205); bigsoundbank.com is not reachable "
               "from the build environment. Scrapped per user: no manual input. Factory sound-alike I01 is delivered.",
    "OBJ:Z03": "Needs the original CC0 WAV 'Zipper Regular Pull Deep 02' (Freesound #536237; original download "
               "requires a Freesound login and freesound.org is not reachable). Scrapped per user: no manual input. "
               "Synthesized Z01/Z02 are delivered.",
    "GOA:p63:dotted8": "Defining setting (BPM-synced dotted-1/8 Delay division) has no documented encoding in the "
                       "installed parameter map; the recipe requires resolving it in the Serum UI. Scrapped per user: "
                       "no manual input. Parent Two Open Windows is delivered.",
}


# ---------------------------------------------------------------- naming / placement
def kit_role(rec, grid_role):
    rid = rec["id"]
    label = rec["description"].split(".")[0].lower()
    suf = rid.split("-")[1]
    if suf == "B":
        return "808"
    if suf == "K":
        return "Kick"
    if suf == "S":
        return "Clap" if "clap" in label else "Snare"
    if suf == "C":
        return "Clap"
    if suf == "H":
        return "Hat"
    if suf == "O":
        return "Open Hat"
    if suf in ("P", "R"):
        return "Perc"
    if suf == "X":
        return "Crash"
    raise ValueError(rid)


def kit_kit_name(h2):
    return re.sub(r"^\d+ ", "", h2)


BONUS_FOLDER = {"K01": "Kicks & 808s", "B01": "Kicks & 808s", "B04": "Kicks & 808s", "B05": "Kicks & 808s",
                "S03": "Snares & Claps", "S04": "Snares & Claps", "H04": "Hats & Timekeepers",
                "H05": "Hats & Timekeepers", "H07": "Hats & Timekeepers", "P03": "Percussion & Foley",
                "P04": "Percussion & Foley", "P05": "Percussion & Foley", "P07": "Percussion & Foley",
                "P09": "Percussion & Foley", "X02": "Fills & FX", "X03": "Fills & FX", "X04": "Fills & FX",
                "X05": "Fills & FX", "X06": "Fills & FX"}
CLS_FOLDER = {"P": "Pads & Sustains", "K": "Keys, Organs & Stabs", "L": "Lead Doubles & Replies",
              "Q": "Plucks & Rhythm", "B": "Bass Layers"}
IDL_FOLDER = {"I": "01 End of Transmission", "II": "02 Memory Card Lobby", "III": "03 Atrium Screensaver"}
TRN_FOLDER = {"R": "Risers & Swells", "I": "Impacts & Drops", "P": "Pickups & Turnarounds", "B": "Bridges & Downlifters"}


def obj_folder(rid):
    if rid[0] in "TI":
        return "Storms & Ice"
    if rid[0] in "RCZ" or rid == "E01":
        return "Mechanical Motion"
    return "Buzz & Resonance"


def xfx_folder(rid):
    if rid[0] == "D":
        return "Drive & Digital Dirt"
    if rid[0] == "M" or rid == "X05":
        return "Modulation & Stereo"
    if rid[0] == "S" or rid in ("X03", "X04"):
        return "Delay, Reverb & Convolution"
    if rid[0] == "A":
        return "Compression, EQ & Filters"
    if rid in ("X01", "X02"):
        return "Frequency Shifting"
    return "Split-Band & Mid-Side"


def placement(rec):
    b = rec["book"]
    rid = rec.get("id", "")
    if b == "KIT":
        if rec["h2"] == "Bonus sounds":
            return f"13 Bonus Sounds/{BONUS_FOLDER[rid]}", rec["name"], ""
        kit = kit_kit_name(rec["h2"])
        folder = rec["h2"]
        role = kit_role(rec, None)
        voice = rec["name"]
        if voice == f"{kit} {role}":
            name = f"{role} - {kit}"
        else:
            name = f"{role} - {voice}"
        return folder, name, role
    if b == "CLS":
        return CLS_FOLDER[rid[0]], rec["name"], ""
    if b == "IDL":
        vol = re.match(r"(I+)\d", rid).group(1)
        return IDL_FOLDER[vol], rec["name"], ""
    if b == "TRN":
        return TRN_FOLDER[rid[0]], rec["name"], ""
    if b == "OBJ":
        return obj_folder(rid), rec["name"], ""
    if b == "XFX":
        return xfx_folder(rid), rec["name"], ""
    if b in ("GOA",):
        return rec["folder"], rec["name"], ""
    if b == "RES":
        return rec["folder"], rec["name"], ""
    raise ValueError(b)


# ---------------------------------------------------------------- spec compilation
def _osc(o: dict) -> dict:
    d = {k: v for k, v in o.items() if k in OSC_FIELDS and v is not None}
    if d.get("filter_routing") == "F1":
        d["filter_routing"] = "filter"
    if not d.get("enabled", True):
        return {"enabled": False}
    return d


def _filters(fil: dict) -> list[dict]:
    out = []
    n = max(fil) + 1 if fil else 0
    for i in range(n):
        f = fil.get(i, {"enabled": False})
        out.append({k: v for k, v in f.items() if k in FILTER_FIELDS and v is not None} if f.get("enabled", True)
                   else {"enabled": False})
    return out


def _envs(env: dict) -> list[dict]:
    if not env:
        return []
    out = []
    for i in range(max(env) + 1):
        e = env.get(i)
        out.append({k: v for k, v in (e or FIXTURE_ENV).items() if v is not None})
    return out


def _lfos(lfos: list) -> list[dict]:
    if not lfos:
        return []
    by = {l["index"]: l for l in lfos}
    out = []
    for i in range(max(by) + 1):
        l = by.get(i)
        if l is None:
            out.append({"rate": 0.0, "mode": "Free"})
            continue
        d = {k: v for k, v in l["params"].items() if k in LFO_FIELDS and v is not None}
        if l.get("curve"):
            d["curve"] = l["curve"]
        out.append(d)
    return out


def _macros(macros: list) -> list[dict]:
    if not macros:
        return []
    by = {int(m["source"].replace("macro", "")): m for m in macros}
    return [{"name": by[i]["name"], "value": by[i]["value"]} if i in by else {"name": "", "value": 0.0}
            for i in range(max(by) + 1)]


def _fx(fx: list) -> list[dict]:
    out = []
    for f in sorted(fx, key=lambda x: x["index"]):
        out.append({"type": f["type"], "rack": f.get("rack", 0),
                    "wet": 100.0 if f.get("wet") is None else f["wet"], "params": dict(f["params"])})
    return out


def _routes(routes: list) -> list[dict]:
    out = []
    for r in routes:
        d = {"source": r["source"], "destination": r["destination"], "amount": r["amount"],
             "bipolar": bool(r["bipolar"])}
        if r.get("aux_source"):
            d["aux_source"] = r["aux_source"]
        d["aux_inverted"] = bool(r.get("aux_inverted") or False)
        out.append(d)
    return out


def _goated_routing(rec, oscs):
    rt = rec.get("filter_routing_text", {})
    f0 = rec.get("filters", {}).get(0, {})
    for name, slot in SLOT_NAMES.items():
        o = oscs[slot]
        if not o.get("enabled") or "filter_routing" in o:
            continue
        if name in rt.get("bypass", []):
            o["filter_routing"] = "master"
        elif name in rt.get("through", []) or (rt.get("through_all_enabled") and f0.get("enabled")):
            o["filter_routing"] = "filter"
        elif rt.get("through") and "Noise only" in rec.get("filter_text", ""):
            o["filter_routing"] = "master"
    return oscs


def compile_rec(rec: dict, display_name: str, seed: str | None = None) -> tuple[dict, list[str]]:
    notes = []
    oscs = [_osc(rec["oscillators"].get(i, {"enabled": False})) for i in range(5)]
    for o in oscs:
        # Route "Dry" = slot bypasses F1 (GOATED build reference); same enum as text "bypass".
        if str(o.get("filter_routing", "")).lower() == "dry":
            o["filter_routing"] = "master"
        # Semitone field is limited to +/-12: carry whole octaves into octave, pitch unchanged.
        st = o.get("semitone")
        if isinstance(st, (int, float)) and abs(st) > 12:
            carry = int(st / 12)
            o["octave"] = float(o.get("octave") or 0.0) + carry
            o["semitone"] = float(st - 12 * carry)
            notes.append(f"semitone {st:+g} written as octave {carry:+d} / semitone {o['semitone']:+g} (same pitch)")
    if rec["book"] == "GOA":
        oscs = _goated_routing(rec, oscs)
    for o in oscs:
        for k in ("sample_playback_source", "granular_source", "spectral_source"):
            if o.get(k) == SEED_PLACEHOLDER:
                if not seed:
                    raise ValueError("seed WAV not resolved")
                o[k] = seed
                notes.append(f"{k}=SOURCE_WAV resolved to verified seed fixture {seed}")
    desc = rec.get("description") or ""
    spec = {"name": display_name, "description": desc[:400], "oscillators": oscs,
            "filters": _filters(rec.get("filters", {})), "envelopes": _envs(rec.get("envelopes", {})),
            "lfos": _lfos(rec.get("lfos", [])), "macros": _macros(rec.get("macros", [])),
            "fx_chain": _fx(rec.get("fx", [])), "mod_routes": _routes(rec.get("mod_routes", [])),
            "global": {k: v for k, v in rec.get("global", {}).items() if k in GLOBAL_FIELDS and v is not None}}
    for k in ("poly_count",):
        if k in spec["global"]:
            spec["global"][k] = float(spec["global"][k])
    if rec.get("arp"):
        a = {k: v for k, v in rec["arp"].items() if k in ARP_FIELDS and v is not None}
        if rec.get("pattern"):
            a["pattern"] = rec["pattern"]
        spec["arp"] = a
    return spec, notes


# ---------------------------------------------------------------- GOATED special cases
def goated_specials(rec):
    """Apply recipe text that lives outside the tables (OSCILLATOR SETTINGS,
    CUSTOM WAVETABLE) onto the normalized record. Returns provenance notes."""
    n = rec["name"]
    notes = []
    if n == "Tinsel Piano":
        rec["oscillators"][0].update(multisample_env_attack=0.0, multisample_env_release=0.21)
        notes.append("OSCILLATOR SETTINGS: A multisample envelope Attack 0 s, Release 0.21 s")
    elif n == "Choir in the Static":
        rec["oscillators"][1].update(multisample_env_attack=0.11, multisample_env_release=0.4)
        notes.append("OSCILLATOR SETTINGS: B multisample envelope Attack 0.11 s, Release 0.4 s")
    elif n == "Shatter and Settle":
        rec["oscillators"][0].update(warp_mode2="filter_lpf", warp_amount2=0.16)
        notes.append("OSCILLATOR SETTINGS: A secondary warp filter_lpf amount 0.16")
    elif n == "Hollow Sun":
        frames = [json.loads(x.replace("\\", "")) for x in
                  re.findall(r"F\d (\\?\[[^\]]*\\?\])", rec["notes"]["CUSTOM WAVETABLE"])]
        assert len(frames) == 4 and all(len(f) == 16 for f in frames), frames
        rec["oscillators"][0]["custom_harmonics"] = frames
        notes.append("CUSTOM WAVETABLE: 4 frames x 16 harmonics from recipe page 69")
    return notes


def goated_variant_targets(rec):
    """Inline builds derived from a parent (each carries its parent link)."""
    out = []
    n = rec["name"]
    if n in ("Wrong Staircase", "Signal Lantern"):
        v = rec["variants"]["Free-time fallback"]
        child = copy.deepcopy(rec)
        child.pop("arp", None)
        child.pop("pattern", None)
        child["oscillators"][0]["volume"] = 0.008
        child["envelopes"] = v["envelopes"]
        child["mod_routes"] = v["mod_routes"]
        child["lfos"] = v["lfos"]
        child["macros"] = []
        child["arp"] = {"enabled": False}
        child["description"] = v["intro"].split(" Use the same")[0]
        out.append(("ftp", f"{n} - Free-Time Pulse", child,
                    "Free-time fallback: parent oscillators/Filter 1/FX/Global; arp.enabled=false; A volume=0.008; "
                    "envelopes, matrix and LFO replaced from the fallback section; macros none"))
    if n == "Sugar Static":
        child = copy.deepcopy(rec)
        o = child["oscillators"]
        o[0] = {**o[0], "wavetable": "analog_basic", "table_position": 0.0, "volume": 0.43, "octave": 0.0,
                "semitone": 0.0, "fine": 0.0, "pan": 0.0}
        o[1] = {**o[1], "wavetable": "flute", "table_position": 142.0, "volume": 0.13, "octave": 0.0,
                "semitone": 0.0, "fine": 0.0, "pan": 0.0}
        child["filters"] = {0: {"enabled": True, "type": "lowpass_12", "cutoff": 0.67, "resonance": 12.0,
                                "drive": 0.0, "wet": 100.0}, 1: {"enabled": False}}
        child["envelopes"] = {0: {"attack": 0.012, "hold": 0.0, "decay": 0.29, "sustain": 0.75, "release": 0.13}}
        child["fx"] = [{"index": 0, "type": "FXDistortion", "rack": 0, "wet": 6.0,
                        "params": {"kParamMode": "kDownsample", "kParamDrive": 28.0}}]
        child["mod_routes"] = [
            {"source": "velocity", "destination": "filter0.cutoff", "amount": 11.0, "bipolar": False,
             "aux_source": None, "aux_inverted": False},
            {"source": "macro0", "destination": "fx0.wet", "amount": 25.0, "bipolar": False,
             "aux_source": None, "aux_inverted": False}]
        child["macros"] = [{"source": "macro0", "name": "Pixel", "value": 27.0}]
        child["global"] = {"mono": True, "poly_count": 1.0, "master_volume": 0.46, "portamento_time": 0.0}
        child["description"] = "Mono variation of Sugar Static: a dry rounded lead with a light downsampled grit on the stronger peaks."
        out.append(("monods", "Sugar Static - Mono Downsample", child, "Mono downsample variation applied over parent"))
    if n == "Two Open Windows":
        out.append(("dotted8", "Two Open Windows - Dotted Eighth", None, "Tempo-synced dotted-eighth variation"))
    return out


# ---------------------------------------------------------------- inventory
def inventory():
    targets = []
    for bk in ("KIT", "CLS", "IDL", "TRN", "OBJ", "XFX"):
        recs, _ = parse_b.parse_book(bk)
        for r in recs:
            folder, name, role = placement(r)
            key = f"{bk}:{r['id']}"
            parent = ""
            if bk in ("IDL", "TRN") and r["id"].endswith("B") and r["id"][:-1] in {x["id"] for x in recs}:
                parent = f"{bk}:{r['id'][:-1]}"
            compat = ("Conditional" if ("conditional" in (r.get("compatibility") or "").lower()
                                         or r["id"].endswith("B") or (bk == "XFX" and r["id"][0] == "X"))
                      else "Core")
            if bk == "TRN":
                m = re.search(r"·\s*(Accent|Underlay)", r["description"])
                tag = m.group(1) if m else ""
            else:
                tag = ""
            targets.append({"key": key, "book": bk, "source_file": r["source_file"], "anchor": r["anchor"],
                            "lines": f"{r['line_start']}-{r['line_end']}", "orig_id": r["id"],
                            "orig_name": r["name"], "parent": parent, "bank": r["bank"], "folder": folder,
                            "name": name, "role": role or r["description"].split(".")[0], "compat": compat,
                            "transition_use": tag, "rec": r})
    grecs, _ = parse_goated.parse_book()
    for r in grecs:
        key = f"GOA:{r['id']}"
        special = goated_specials(r)
        targets.append({"key": key, "book": "GOA", "source_file": r["source_file"], "anchor": r["anchor"],
                        "lines": f"{r['line_start']}-{r['line_end']}", "orig_id": f"{r['num']:02d}/80",
                        "orig_name": r["name"], "parent": "", "bank": r["bank"], "folder": r["folder"],
                        "name": r["name"], "role": r["role"].replace("&amp;", "&"), "compat": r["compat"],
                        "transition_use": "", "rec": r, "special_notes": special})
        for suf, vname, child, why in goated_variant_targets(r):
            targets.append({"key": f"{key}:{suf}", "book": "GOA", "source_file": r["source_file"],
                            "anchor": r["anchor"], "lines": f"{r['line_start']}-{r['line_end']}",
                            "orig_id": f"{r['num']:02d}/80 variant", "orig_name": vname, "parent": key,
                            "bank": r["bank"], "folder": r["folder"], "name": vname,
                            "role": r["role"].replace("&amp;", "&"), "compat": r["compat"],
                            "transition_use": "", "rec": child, "special_notes": [why]})
    rrecs, _ = parse_res.parse_book()
    for r in rrecs:
        targets.append({"key": f"RES:{r['id']}", "book": "RES", "source_file": r["source_file"],
                        "anchor": r["anchor"], "lines": f"{r['line_start']}-{r['line_end']}", "orig_id": r["id"],
                        "orig_name": r["name"], "parent": "", "bank": r["bank"], "folder": r["folder"],
                        "name": r["name"], "role": r["headline"].split("·")[1].strip() if "·" in r["headline"] else "",
                        "compat": "Conditional", "transition_use": "", "rec": r,
                        "dropin": r["dropin"]})
    # names: filesystem-safe, unique case-insensitively across the whole pack
    seen = {}
    for t in targets:
        t["final_name"] = safe_name(t["name"])
        t["planned_path"] = f"{t['bank']}/{t['folder']}/{t['final_name']}.SerumPreset"
        t["status"] = "Scrapped" if t["key"] in SCRAPPED else "Planned"
        t["scrap_reason"] = SCRAPPED.get(t["key"], "")
        low = t["final_name"].lower()
        seen.setdefault(low, []).append(t["key"])
    dups = {k: v for k, v in seen.items() if len(v) > 1}
    return targets, dups


if __name__ == "__main__":
    import collections
    T, dups = inventory()
    print("targets", len(T), "dups", dups)
    print(collections.Counter(t["bank"] for t in T))
    print("scrapped", [t["key"] for t in T if t["status"] == "Scrapped"])
