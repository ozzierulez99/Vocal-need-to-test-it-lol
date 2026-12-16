"""Parser for the six books that share the key=value recipe layout
(Kits, Classic Layers, Idle Signals, Transitions, Object Instruments,
Effects Overdrive). Produces normalized recipe records (no defaults
invented: only what the recipe states, plus parse provenance)."""
from __future__ import annotations

import re

from common import SRC, coerce, github_anchor, kvs, points, strip_md, table_rows

LABELS = (
    "**Oscillators**", "**Filters and routing**", "**Envelopes**", "**LFOs", "**Modulation matrix**",
    "**Macros", "**FX in serial rack order**", "**FX.**", "**Global.**", "**Verify.**",
    "**Branch order.**", "**Play.**", "**Compatibility.**", "**In the mix.**", "**Effect first.**",
)

BOOKS = {
    "KIT": ("Twelve-Song-Kits-and-Bonus-Sounds-Serum-MCP.md", "02 Drum Kits & 808s"),
    "CLS": ("Room-for-the-Lead-Classic-Support-Serum-MCP.md", "03 Classic Layers"),
    "IDL": ("Idle-Signals-Serum-2-Trilogy.md", "04 Idle Signals"),
    "TRN": ("Between-Sections-Serum-2-Transition-Bank.md", "05 Transitions & Fills"),
    "OBJ": ("Things-You-Can-Play-Object-Sounds-Serum-MCP.md", "06 Object Instruments & Foley"),
    "XFX": ("Effects-Overdrive.md", "07 Extreme FX"),
}


def _block(lines, label):
    """Lines belonging to a bold-labelled section (label line included)."""
    out, on = [], False
    for ln in lines:
        if ln.startswith(label):
            on = True
            out.append(ln)
            continue
        if on and any(ln.startswith(l) for l in LABELS):
            break
        if on:
            out.append(ln)
    return out


def _para(lines, label):
    b = _block(lines, label)
    return strip_md(" ".join(x for x in b if x.strip()))[len(strip_md(label)):].strip() if b else ""


def parse_lfos(block: list[str]) -> list[dict]:
    text = "\n".join(block)
    if re.search(r"\*\*LFOs\.\*\*\s*None", text):
        return []
    # split into chunks starting at each "LFO n · `lfoK`"
    starts = [m.start() for m in re.finditer(r"LFO\s*\d+\s*·\s*`lfo\d`", text)]
    lfos = []
    for i, s in enumerate(starts):
        chunk = text[s: starts[i + 1] if i + 1 < len(starts) else len(text)]
        idx = int(re.search(r"`lfo(\d)`", chunk).group(1))
        cpos = chunk.find("Curve")
        head, curve_txt = (chunk[:cpos], chunk[cpos:]) if cpos >= 0 else (chunk, "")
        params = kvs(head)
        t = re.search(r"`tension=([\d.]+)`\s*on every point", curve_txt)
        default_t = float(t.group(1)) if t else 0.5
        if t:
            curve_txt = curve_txt.replace(t.group(0), "")
        pts = points(curve_txt, default_t)
        lfos.append({"index": idx, "params": params, "curve": pts, "raw": strip_md(chunk)})
    return lfos


def parse_recipe(book_key: str, lines: list[str], line0: int) -> dict:
    head = lines[0][4:].strip()
    m = re.match(r"(\S+)\s+(.*)$", head)
    rid, name = m.group(1), m.group(2).strip()
    # description: first non-empty paragraph after heading that starts with bold label
    desc = ""
    for ln in lines[1:]:
        if ln.strip():
            desc = strip_md(ln)
            break
    rec = {
        "book": book_key, "id": rid, "name": name, "heading": head, "anchor": github_anchor(head),
        "line_start": line0, "line_end": line0 + len(lines) - 1, "description": desc,
        "play": _para(lines, "**Play.**"), "compatibility": _para(lines, "**Compatibility.**"),
        "verify": _para(lines, "**Verify.**"), "branch_order": _para(lines, "**Branch order.**"),
        "in_the_mix": _para(lines, "**In the mix.**"),
    }
    # oscillators
    osc = {}
    for row in table_rows(_block(lines, "**Oscillators**")):
        slot = int(re.match(r"\s*(\d)", row[0]).group(1))
        osc[slot] = {"engine_label": strip_md(row[1]), **kvs(row[2])}
    rec["oscillators"] = osc
    fil = {}
    fb = _block(lines, "**Filters and routing**")
    for row in table_rows(fb):
        fil[int(row[0])] = kvs(row[1])
    rec["filters"] = fil
    rec["routing_text"] = [strip_md(l) for l in fb if "→" in l or "->" in l]
    env = {}
    for row in table_rows(_block(lines, "**Envelopes**")):
        i = int(re.search(r"env(\d)", row[0]).group(1))
        a, h, d, s, r = (coerce(c.strip("`")) for c in row[1:6])
        env[i] = {"attack": a, "hold": h, "decay": d, "sustain": s, "release": r}
    rec["envelopes"] = env
    rec["lfos"] = parse_lfos(_block(lines, "**LFOs"))
    routes = []
    for row in table_rows(_block(lines, "**Modulation matrix**")):
        routes.append({
            "source": row[0].strip("` "), "destination": row[1].strip("` "),
            "amount": coerce(row[2].strip("` ")), "bipolar": coerce(row[3].strip("` ")),
            "aux_source": coerce(row[4].strip("` ")), "aux_inverted": coerce(row[5].strip("` ")),
        })
    rec["mod_routes"] = routes
    macros = []
    mb = _block(lines, "**Macros")
    for row in table_rows(mb):
        macros.append({"source": row[0].strip("` "), "name": strip_md(row[1]), "value": coerce(row[2]),
                       "at_min": strip_md(row[3]) if len(row) > 3 else "", "at_max": strip_md(row[4]) if len(row) > 4 else ""})
    rec["macros"] = macros
    fx = []
    for row in table_rows(_block(lines, "**FX in serial rack order**")):
        wet = row[3].strip("` ")
        fx.append({"index": int(re.search(r"\d+", row[0]).group()), "type": row[1].strip("` "),
                   "rack": int(coerce(row[2])), "wet": None if wet in ("—", "-", "") else coerce(wet),
                   "params": kvs(row[4])})
    rec["fx"] = fx
    fxb = _block(lines, "**FX in serial rack order**")
    rec["fx_note"] = strip_md(" ".join(l for l in fxb if l.strip() and not l.startswith("|"))[len("**FX in serial rack order**"):])
    rec["global"] = kvs(" ".join(_block(lines, "**Global.**")))
    return rec


def parse_book(book_key: str) -> tuple[list[dict], list[str]]:
    fname, bank = BOOKS[book_key]
    text = (SRC / fname).read_text().split("\n")
    recipes = []
    h2 = None
    idx = [i for i, l in enumerate(text) if l.startswith("### ") or l.startswith("## ")]
    for n, i in enumerate(idx):
        j = idx[n + 1] if n + 1 < len(idx) else len(text)
        if text[i].startswith("## "):
            h2 = text[i][3:].strip()
            continue
        block = text[i:j]
        if not any(l.startswith("**Oscillators**") for l in block):
            continue
        rec = parse_recipe(book_key, block, i + 1)
        rec["source_file"] = fname
        rec["h2"] = h2
        rec["bank"] = bank
        recipes.append(rec)
    return recipes, text


if __name__ == "__main__":
    import json, sys
    for k in BOOKS:
        r, _ = parse_book(k)
        print(k, len(r), [x["id"] for x in r][:40])
    if len(sys.argv) > 1:
        bk, rid = sys.argv[1], sys.argv[2]
        r, _ = parse_book(bk)
        print(json.dumps([x for x in r if x["id"] == rid][0], indent=1))
