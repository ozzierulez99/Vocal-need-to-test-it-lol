"""Parser for GOATED-RECIPES.md (page-based layout). Merges CONTINUED pages
into the parent recipe, splits Free-time fallback / variation sections out,
and emits the same normalized record shape as parse_b."""
from __future__ import annotations

import json
import re

from common import SRC, coerce, points, strip_md, table_rows

FNAME = "GOATED-RECIPES.md"
BANK = "01 Signature Instruments"
ROLE_FOLDER = {
    "LEADS & HOOKS": "Leads & Hooks", "KEYS & CHORDS": "Keys & Chords", "PLUCKS & PERCUSSION": "Plucks & Percussion",
    "BASS": "Bass & Subs", "RHYTHM & ECHOES": "Rhythm & Echoes", "PADS & ATMOSPHERES": "Pads & Atmospheres",
    "PRINT & RESAMPLE": "Print & Resample",
}
SLOTS = {"A": 0, "B": 1, "C": 2, "Noise": 3, "Sub": 4}
WT_ALIASES = {"default", "analog_basic", "analog_warm", "pwm", "analog_mini", "warm_sub", "digital_fm",
              "harmonic_smooth", "dying_sine", "acid", "fm_piano", "flute"}
SUB_SHAPES = {"saw", "square", "triangle", "pulse", "round_rect"}
NOISE = {"White", "Pink", "Brown", "Geiger"}
MULTI = {"choir_ah", "piano_grand", "synth_sid", "guitar_ac", "violins", "brass_french_horn", "epiano_suitcase",
         "synth_pad_superjx", "mallet_balafon", "strings_full"}
KV2 = re.compile(r"([A-Za-z_][A-Za-z_0-9.]*)\s*=\s*(\"[^\"]*\"|[^\s,;]+)")


def _c(cell: str):
    return coerce(cell.strip().strip("`").strip())


def parse_osc_table(lines):
    osc, notes = {}, []
    for row in table_rows(lines):
        slot_name = row[0].strip("` ")
        slot = SLOTS[slot_name]
        src = row[1].strip("` ")
        d = {"source_cell": src}
        if src == "Off":
            osc[slot] = {"enabled": False, **d}
            continue
        d["enabled"] = True
        if slot <= 2:
            if src in WT_ALIASES:
                d["wavetable"] = src
            elif src in MULTI:
                d["multisample_source"] = src
            elif src == "custom_harmonics":
                d["custom_harmonics"] = "SEE_RECIPE"
            else:
                d["asset_unresolved"] = src
        elif slot == 3:
            d["noise_type"] = src
        else:
            d["sub_shape"] = src
        cols = ["table_position", "octave", "semitone", "fine", "volume", "pan"]
        for k, cell in zip(cols, row[2:8]):
            v = _c(cell)
            if v is not None:
                d[k] = v
        ud = row[8].strip("` ")
        if "/" in ud:
            u, det = ud.split("/")
            d["unison"], d["detune"] = float(u), float(det)
        wa = row[9].strip("` ")
        if wa not in ("-", ""):
            wm, amt = wa.split("/")
            d["warp_mode"], d["warp_amount"] = wm, float(amt)
        rt = row[10].strip("` ")
        if rt not in ("-", ""):
            d["filter_routing"] = rt
        osc[slot] = d
    return osc


def parse_filter_text(text: str):
    t = strip_md(text)
    filters, routing = {0: {}, 1: {"enabled": False}}, {}
    m = re.match(r"F1 (\w+) • Cutoff ([\d.]+) • Res ([\d.]+) • Drive ([\d.]+) • Wet ([\d.]+)(?: • Var ([\d.]+))?", t)
    if m:
        f = {"enabled": True, "type": m.group(1), "cutoff": float(m.group(2)), "resonance": float(m.group(3)),
             "drive": float(m.group(4)), "wet": float(m.group(5))}
        if m.group(6):
            f["var"] = float(m.group(6))
        filters[0] = f
    elif t.startswith("F1 off") or "Filter 1 enabled=false" in t:
        filters[0] = {"enabled": False}
    else:
        m = re.search(r"Filter 1 (.*?)\.(?:\s|$)", t)
        seg = t[t.find("Filter 1"): t.find("Filter 2") if "Filter 2" in t else len(t)]
        f = {}
        for k, v in KV2.findall(seg):
            if k in ("enabled", "type", "cutoff", "resonance", "drive", "stereo", "wet", "key_track", "var"):
                f[k] = coerce(v.rstrip("."))
        filters[0] = f
    if re.search(r"Filter 2 enabled=true|F2 on", t):
        raise ValueError("F2 enabled: needs manual parse: " + t)
    # routing text
    m = re.search(r"Active sources \(([^)]*)\) pass through Filter 1", t)
    if m:
        routing["through"] = [s.strip() for s in m.group(1).split(",")]
    m = re.search(r"((?:[A-C]|Noise|Sub)(?:(?:, | and )(?:[A-C]|Noise|Sub))*) pass(?:es)? through Filter 1", t)
    if m and "through" not in routing:
        routing["through"] = re.split(r", | and ", m.group(1))
    m = re.search(r"((?:[A-C]|Noise|Sub)(?:(?:, | and )(?:[A-C]|Noise|Sub))*) bypass F1", t)
    if m:
        routing["bypass"] = re.split(r", | and ", m.group(1))
    if "Noise only" in t:
        routing["through"] = ["Noise"]
    if "Both sources through F1" in t:
        routing["through_all_enabled"] = True
    return filters, routing, t


def parse_env(lines):
    env = {}
    for row in table_rows(lines):
        i = int(re.search(r"env(\d)", row[0]).group(1))
        a, h, d, s, r = (_c(c) for c in row[1:6])
        env[i] = {"attack": a, "hold": h, "decay": d, "sustain": s, "release": r}
    return env


def parse_matrix(lines):
    out = []
    for row in table_rows(lines):
        out.append({"source": row[0].strip("` "), "destination": row[1].strip("` "), "amount": _c(row[2]),
                    "bipolar": _c(row[3]), "aux_source": _c(row[4]), "aux_inverted": _c(row[5])})
    return out


def parse_movement(lines):
    text = "\n".join(lines)
    heads = list(re.finditer(r"^(LFO ?(\d+) ?(?:/ ?lfo(\d)|\(lfo(\d)\)))(.*)$", text, re.M))
    lfos = []
    for n, h in enumerate(heads):
        body = text[h.end(): heads[n + 1].start() if n + 1 < len(heads) else len(text)]
        idx = int(h.group(3) or h.group(4))
        head = h.group(5)
        p = {}
        if "•" in head:
            parts = [x.strip() for x in head.split("•")]
            p["mode"] = parts[0]
            for part in parts[1:]:
                m = re.match(r"([\d.]+) nominal Hz", part)
                if m:
                    p["rate"] = float(m.group(1)); continue
                m = re.match(r"Delay ([\d.]+) s", part)
                if m:
                    p["delay"] = float(m.group(1)); continue
                m = re.match(r"Rise ([\d.]+) s", part)
                if m:
                    p["rise"] = float(m.group(1)); continue
                m = re.match(r"Smooth ([\d.]+)", part)
                if m:
                    p["smooth"] = float(m.group(1)); continue
                kv = KV2.findall(part)
                if kv:
                    for k, v in kv:
                        p[k] = coerce(v)
                    continue
                p.setdefault("_unparsed", []).append(part)
        else:
            for k, v in KV2.findall(head):
                p[k] = coerce(v.rstrip("."))
        fence = re.search(r"```text\n(.*?)```", body, re.S)
        pts = points(fence.group(1)) if fence else []
        lfos.append({"index": idx, "params": p, "curve": pts, "raw": strip_md(h.group(0) + " " + body[:400])})
    return lfos


def parse_macro(lines, idx=0):
    t = strip_md(" ".join(l for l in lines if l.strip()))
    m = re.match(r"(.+?) • Start (\d+(?:\.\d+)?)[ .•]*(.*)$", t)
    if not m:
        raise ValueError("macro: " + t)
    rest = m.group(3)
    mn = re.search(r"(?:^|• )0 (.*?)(?: • 100 |$)", rest)
    mx = re.search(r"100 (.*)$", rest)
    if not mn:
        mn = re.search(r"At 0 (.*?)(?: At 100|$)", rest)
        mx = re.search(r"At 100,? (.*)$", rest)
    return {"source": f"macro{idx}", "name": m.group(1).strip(), "value": float(m.group(2)),
            "at_min": mn.group(1).strip() if mn else "", "at_max": mx.group(1).strip() if mx else "", "raw": t}


def parse_fx(lines):
    t = strip_md(" ".join(l for l in lines if l.strip()))
    fx = []
    if "params={" in t:
        for m in re.finditer(r"(?:Index (\d+), rack (\d+), |Rack (\d+), index (\d+) )(FX\w+), wet=([\d.]+), params=(\{[^}]*\})", t):
            idx = int(m.group(1) or m.group(4)); rack = int(m.group(2) or m.group(3))
            fx.append({"index": idx, "type": m.group(5), "rack": rack, "wet": float(m.group(6)),
                       "params": json.loads(m.group(7))})
        return fx, t
    starts = list(re.finditer(r"(?:(?<=\s)|^)(\d+) (FX[A-Za-z0-9]+)", t))
    for n, s in enumerate(starts):
        chunk = t[s.end(): starts[n + 1].start() if n + 1 < len(starts) else len(t)]
        w = re.search(r"Wet ([\d.]+)", chunk)
        params = {k: coerce(v) for k, v in re.findall(r"(kParam\w+)=(\S+)", chunk)}
        fx.append({"index": int(s.group(1)), "type": s.group(2), "rack": 0,
                   "wet": float(w.group(1)) if w else None, "params": params})
    return fx, t


def parse_kv_line(lines):
    t = strip_md(" ".join(l for l in lines if l.strip()))
    return {k: coerce(v.rstrip(".,")) for k, v in KV2.findall(t)}, t


def split_sections(lines):
    secs, cur, buf = [], None, []
    for ln in lines:
        if ln.startswith("### "):
            if cur is not None or buf:
                secs.append((cur, buf))
            cur, buf = ln[4:].strip(), []
        elif ln.startswith("[By role]") or ln.strip() == "---" or ln.startswith("<a id=") or re.match(r"\*\*[A-Za-z &;]+\*\* &emsp;", ln):
            continue
        else:
            buf.append(ln)
    secs.append((cur, buf))
    return secs


def parse_book():
    text = (SRC / FNAME).read_text().split("\n")
    pages = []
    cur = None
    for i, ln in enumerate(text):
        m = re.match(r'<a id="page-(\d+)"></a>', ln)
        if m:
            cur = {"page": int(m.group(1)), "start": i + 1, "lines": []}
            pages.append(cur)
            continue
        if cur:
            cur["lines"].append(ln)
    recipes = []
    for pg in pages:
        L = pg["lines"]
        h2 = [l for l in L if l.startswith("## ")]
        role_line = next((l for l in L if re.match(r"\*\*[A-Za-z &;]+\*\* &emsp; \d+ / 80", l)), None)
        if not h2 or not role_line:
            continue
        name = h2[0][3:].strip()
        role = strip_md(role_line.split("&emsp;")[0])
        num = int(re.search(r"(\d+) / 80", role_line).group(1))
        if any(l.strip() == "**CONTINUED**" for l in L):
            prev = recipes[-1]
            assert prev["name"] == name, (prev["name"], name)
            prev["lines"] += L[L.index(h2[0]) + 1:]
            prev["pages"].append(pg["page"])
            prev["line_end"] = pg["start"] + len(L)
            continue
        recipes.append({"name": name, "role": role, "num": num, "pages": [pg["page"]], "line_start": pg["start"],
                        "line_end": pg["start"] + len(L), "lines": L[L.index(h2[0]) + 1:]})
    out = []
    for r in recipes:
        out.append(build_record(r))
    return out, text


def build_record(r):
    L = r["lines"]
    intro = [l for l in L[: next((i for i, l in enumerate(L) if l.startswith("### ")), len(L))] if l.strip()]
    label = strip_md(intro[0]) if intro else ""
    m = re.match(r"(CORE|CONDITIONAL|MANUAL)(?:\s*/\s*(.*))?", label)
    compat, rng = (m.group(1).title(), (m.group(2) or "").strip()) if m else ("", "")
    tagline = strip_md(intro[1]) if len(intro) > 1 else ""
    body = strip_md(" ".join(intro[2:]))
    rec = {"book": "GOA", "id": f"p{r['pages'][0]:02d}", "num": r["num"], "name": r["name"], "role": r["role"],
           "folder": ROLE_FOLDER[r["role"].replace("&amp;", "&")], "pages": r["pages"],
           "anchor": f"page-{r['pages'][0]:02d}", "line_start": r["line_start"], "line_end": r["line_end"],
           "compat": compat, "range": rng, "description": tagline, "body": body,
           "source_file": FNAME, "bank": BANK, "lfos": [], "macros": [], "fx": [], "mod_routes": [],
           "envelopes": {}, "global": {}, "notes": {}, "variants": {}}
    target = rec
    for title, buf in split_sections(L):
        if title is None:
            continue
        T = title.upper()
        if title in ("Free-time fallback",) or "variation" in title.lower():
            key = title
            target = {"intro": strip_md(" ".join(b for b in buf if b.strip())), "lfos": [], "mod_routes": [],
                      "envelopes": {}, "notes": {}}
            rec["variants"][key] = target
            continue
        if T == "OSCILLATORS":
            target["oscillators"] = parse_osc_table(buf)
        elif T == "FILTERS AND ROUTING":
            f, routing, txt = parse_filter_text("\n".join(buf))
            target["filters"], target["filter_routing_text"], target["filter_text"] = f, routing, txt
        elif T == "ENVELOPES":
            target["envelopes"] = parse_env(buf)
        elif T == "MOVEMENT":
            target["lfos"] = parse_movement(buf)
        elif T == "MODULATION MATRIX":
            target["mod_routes"] = parse_matrix(buf)
        elif T.startswith("MACRO"):
            n = int(re.search(r"\d+", T).group()) - 1
            target["macros"].append(parse_macro(buf, n))
        elif T == "EFFECTS":
            target["fx"], target["fx_text"] = parse_fx(buf)
        elif T == "GLOBAL":
            target["global"], target["global_text"] = parse_kv_line(buf)
        elif T == "ARPEGGIATOR":
            target["arp"], target["arp_text"] = parse_kv_line(buf)
        elif T == "PATTERN EVENTS":
            fence = re.search(r"```text\n(.*?)```", "\n".join(buf), re.S)
            target["pattern"] = [{"step": int(float(x)), "note_offset": int(float(y)), "length_steps": float(z)}
                                 for x, y, z in re.findall(r"\(([\d.]+),(-?[\d.]+),([\d.]+)\)", fence.group(1))]
        else:
            target["notes"][title] = strip_md(" ".join(b for b in buf if b.strip() and not b.startswith("```")))
    return rec


if __name__ == "__main__":
    import sys
    recs, _ = parse_book()
    print(len(recs))
    if len(sys.argv) > 1:
        r = [x for x in recs if x["name"] == sys.argv[1]][0]
        r.pop("lines", None)
        print(json.dumps(r, indent=1)[:12000])
    else:
        for x in recs:
            print(x["num"], x["id"], x["name"], x["folder"], x["compat"], list(x["variants"]), sorted(x["notes"]))
