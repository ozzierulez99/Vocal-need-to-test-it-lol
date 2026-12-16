"""Parser for Serum_2_Resampling_Recipes.md (numbered-section layout)."""
from __future__ import annotations

import re

from common import SRC, coerce, github_anchor, kvs, points, strip_md, table_rows

FNAME = "Serum_2_Resampling_Recipes.md"
BANK = "08 Resampling Tools"
SLOTS = {"A": 0, "B": 1, "C": 2, "Noise": 3, "Sub": 4}
FOLDER = {"Close Print": "Sample", "Kick Veneer": "Sample", "Offset Loom": "Sample", "Window Runoff": "Sample",
          "Soft Relay": "Granular", "Null Elevator": "Granular", "Splinter Census": "Granular",
          "Moth Alphabet": "Spectral", "Ion Sieve": "Spectral",
          "Copper Reed": "Wavetable", "Carbon Clock": "Wavetable", "Impossible Stamp": "Wavetable"}


def _c(s):
    return coerce(s.strip().strip("`").strip())


def sec(lines, n):
    out, on = [], False
    for l in lines:
        if re.match(rf"### {n}\. ", l):
            on = True
            continue
        if on and l.startswith("### "):
            break
        if on:
            out.append(l)
    return out


def parse_book():
    text = (SRC / FNAME).read_text().split("\n")
    idx = [i for i, l in enumerate(text) if l.startswith("## ")]
    recs = []
    index_rows = {strip_md(r[0]): r for r in table_rows(text[:16])}
    for n, i in enumerate(idx):
        name = text[i][3:].strip()
        if name not in FOLDER:
            continue
        j = idx[n + 1] if n + 1 < len(idx) else len(text)
        L = text[i + 1:j]
        pre = [l for l in sec(L, 1) if l.strip()]
        rec = {"book": "RES", "id": github_anchor(name), "name": name, "anchor": github_anchor(name),
               "line_start": i + 1, "line_end": j, "source_file": FNAME, "bank": BANK, "folder": FOLDER[name],
               "description": strip_md(pre[1]) if len(pre) > 1 else "", "headline": strip_md(pre[0]),
               "compatibility": strip_md(" ".join(sec(L, 2))), "verify": strip_md(" ".join(sec(L, 11))),
               "dropin": strip_md(index_rows[name][2]) if name in index_rows else "",
               "spectrum": strip_md(index_rows[name][3]) if name in index_rows else ""}
        osc = {}
        osec = sec(L, 3)
        rec["dropin_text"] = strip_md(" ".join(l for l in osec if l.strip() and not l.startswith("|")))
        for row in table_rows(osec):
            slot = SLOTS[row[0].strip()]
            if _c(row[1]) is False:
                osc[slot] = {"enabled": False}
                continue
            d = {"enabled": True, "engine_label": strip_md(row[2]).split(",")[0], "dropin": "(drop-in)" in row[2]}
            d.update(kvs(row[2]))
            ost = [x.strip() for x in row[3].split("/")]
            for k, v in zip(("octave", "semitone", "fine"), ost):
                cv = _c(v)
                if cv is not None:
                    d[k] = cv
            for k, cell in (("volume", row[4]), ("pan", row[5])):
                cv = _c(cell)
                if cv is not None:
                    d[k] = cv
            if "/" in row[6]:
                u, det = (x.strip() for x in row[6].split("/"))
                d["unison"], d["detune"] = _c(u), _c(det)
            d.update(kvs(row[7]))
            osc[slot] = d
        rec["oscillators"] = osc
        fil = {}
        fsec = sec(L, 4)
        for row in table_rows(fsec):
            k = int(row[0]) - 1
            if _c(row[1]) is False:
                fil[k] = {"enabled": False}
                continue
            fil[k] = {"enabled": True, "type": _c(row[2]), "cutoff": _c(row[3]), "resonance": _c(row[4]),
                      "drive": _c(row[5]), "wet": _c(row[6]), "output_text": strip_md(row[7])}
            ov = kvs(row[7])
            if "output_routing" in ov:
                fil[k]["output_routing"] = ov["output_routing"]
        rec["filters"] = fil
        rec["routing_text"] = [strip_md(l) for l in fsec if l.strip() and not l.startswith("|")]
        env = {}
        for row in table_rows(sec(L, 5)):
            m = re.search(r"env(\d)", row[0])
            i_env = int(m.group(1)) if m else (0 if "ENV 1" in row[0] else int(re.search(r"ENV (\d)", row[0]).group(1)) - 1)
            a, h, d_, s, r = (_c(c) for c in row[1:6])
            env[i_env] = {"attack": a, "hold": h, "decay": d_, "sustain": s, "release": r}
        rec["envelopes"] = env
        lfos = []
        for row in table_rows(sec(L, 6)):
            i_l = int(re.search(r"lfo(\d)", row[0]).group(1))
            rate = float(re.match(r"`?([\d.]+)", row[3]).group(1))
            lfos.append({"index": i_l, "params": {"mode": _c(row[1]), "beat_sync": _c(row[2]), "rate": rate,
                                                  "mono": _c(row[4])},
                         "timing": strip_md(row[5]), "rate_label": strip_md(row[3]), "curve": points(row[6])})
        rec["lfos"] = lfos
        routes = []
        for row in table_rows(sec(L, 7)):
            aux = _c(row[5])
            ai = _c(row[6])
            routes.append({"source": _c(row[1]), "destination": _c(row[2]), "amount": _c(row[3]),
                           "bipolar": _c(row[4]), "aux_source": aux, "aux_inverted": bool(ai) if ai is not None else False})
        rec["mod_routes"] = routes
        macros = []
        for row in table_rows(sec(L, 8)):
            macros.append({"source": _c(row[0]), "name": strip_md(row[1]), "value": _c(row[2]),
                           "at_min": strip_md(row[3]), "at_max": strip_md(row[4])})
        rec["macros"] = macros
        fx = []
        fsec9 = sec(L, 9)
        for row in table_rows(fsec9):
            w = _c(row[3])
            fx.append({"index": int(re.search(r"\d+", row[0]).group()), "rack": int(_c(row[1])),
                       "type": _c(row[2]), "wet": w, "params": kvs(row[4]), "params_text": strip_md(row[4])})
        rec["fx"] = fx
        rec["fx_note"] = strip_md(" ".join(l for l in fsec9 if l.strip() and not l.startswith("|")))
        rec["global"] = kvs(" ".join(sec(L, 10)))
        recs.append(rec)
    return recs, text


if __name__ == "__main__":
    import json, sys
    r, _ = parse_book()
    print(len(r))
    for x in r:
        print(x["name"], x["folder"], [ (s, o.get("engine_label")) for s, o in x["oscillators"].items() if o.get("enabled")],
              len(x["lfos"]), len(x["mod_routes"]), len(x["macros"]), [f["type"] for f in x["fx"]], x["global"])
    if len(sys.argv) > 1:
        print(json.dumps([x for x in r if x["name"] == sys.argv[1]][0], indent=1))
