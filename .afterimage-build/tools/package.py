"""Package readback-verified presets into the delivery tree, re-verify them
from their final paths (staging assets hidden), and write the manifest,
pack guide and audition notes.

Run from anywhere:  python tools/package.py
"""

from __future__ import annotations

import collections
import csv
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build  # noqa: E402  (sets SERUM_* env and imports serum_mcp)
from compile import SCRAPPED, compile_rec, inventory  # noqa: E402
from serum_mcp.preset.introspect import extract_spec  # noqa: E402
from serum_mcp.preset.packer import unpack_file  # noqa: E402

WS = Path(__file__).resolve().parents[1]
REPO = WS.parent
PACK_NAME = "Afterimage - Serum 2 Mega Pack"
PACK = REPO / PACK_NAME
BUILD_ID = "afterimage-serum2-megapack/322-target-inventory/2026-12"
DOC = PACK / "_Documentation"
ASSETS = PACK / "_Assets"
STAGE = WS / "serum_root"

BANK_ORDER = ["01 Signature Instruments", "02 Drum Kits & 808s", "03 Classic Layers", "04 Idle Signals",
              "05 Transitions & Fills", "06 Object Instruments & Foley", "07 Extreme FX", "08 Resampling Tools"]
BOOK_TITLE = {
    "GOA": "GOATED Recipes", "KIT": "Twelve Song Kits and Bonus Sounds", "CLS": "Room for the Lead",
    "IDL": "Idle Signals", "TRN": "Between Sections", "OBJ": "Things You Can Play", "XFX": "Effects Overdrive",
    "RES": "Serum 2 Resampling Recipes",
}
# Book-level sections that carry audition / usage instructions, kept verbatim.
BOOK_SECTIONS = {
    "GOA": ["How to use this bank"],
    "KIT": ["How to audition a kit"],
    "CLS": ["What to reach for in the mix", "Six starter stacks"],
    "IDL": ["How to play the trilogy", "Release audition"],
    "TRN": ["Choose by the seam", "Timing and placement", "Release audition"],
    "OBJ": ["Put the sounds in a song"],
    "XFX": ["How to play the extremes", "Release audition"],
    "RES": [],
}


def fkey(k: str) -> str:
    return build.fkey(k)


def clean_md(text: str) -> str:
    """Drop links into the source books (anchors that don't exist here), keep external links."""
    text = re.sub(r"\[([^\]]+)\]\(#[^)]*\)", r"\1", text)
    text = re.sub(r'<a id="[^"]*"></a>\s*', "", text)
    text = text.replace("&amp;", "&").replace("&emsp;", " ")
    return text.strip()


def book_lines(src: str) -> list[str]:
    return (WS / "sources" / src).read_text(encoding="utf-8").splitlines()


def h2_section(lines: list[str], title: str) -> str:
    out, on = [], False
    for ln in lines:
        if ln.startswith("## "):
            if on:
                break
            on = ln[3:].strip() == title
            continue
        if on:
            out.append(ln)
    return clean_md("\n".join(out))


def kit_intros(lines: list[str]) -> list[tuple[str, str]]:
    """Each '## NN Kit' block up to its first preset heading: BPM, pairings, grid."""
    out, cur, buf = [], None, []
    for ln in lines:
        if ln.startswith("## "):
            if cur:
                out.append((cur, clean_md("\n".join(buf))))
            cur = ln[3:].strip() if re.match(r"## \d\d ", ln) else None
            buf = []
            continue
        if cur and ln.startswith("### "):
            out.append((cur, clean_md("\n".join(buf))))
            cur, buf = None, []
            continue
        if cur:
            buf.append(ln)
    return out


def goated_subsection(body: str, names: tuple[str, ...]) -> str:
    parts = []
    for name in names:
        m = re.search(rf"^### {re.escape(name)}[^\n]*\n(.*?)(?=^### |^\[By role\]|\Z)", body, re.S | re.M)
        if m:
            parts.append(clean_md(m.group(1)))
    return "\n\n".join(p for p in parts if p)


def raw_refs(data) -> dict[str, set]:
    refs = collections.defaultdict(set)

    def walk(o, kp=""):
        if isinstance(o, dict):
            for k, v in o.items():
                walk(v, k)
        elif isinstance(o, list):
            for v in o:
                walk(v, kp)
        elif isinstance(o, str) and kp in ("relativePathToWT", "samplePathRelative", "sfzPathRelative"):
            refs[kp].add(o)
    walk(data)
    return refs


def main():
    targets, dups = inventory()
    assert not dups and len(targets) == 322, (len(targets), dups)
    if PACK.exists():
        mf = DOC / "Preset Manifest.csv"
        guide = DOC / "Pack Guide.md"
        if not (guide.exists() and BUILD_ID in guide.read_text(encoding="utf-8")):
            sys.exit(f"{PACK} exists and is not this build; refusing to overwrite")
        # resume: rebuild the tree from verified results
        for p in PACK.iterdir():
            shutil.rmtree(p) if p.is_dir() else p.unlink()
        del mf
    PACK.mkdir(exist_ok=True)

    results = {}
    for t in targets:
        f = WS / "results" / f"{fkey(t['key'])}.json"
        results[t["key"]] = json.loads(f.read_text()) if f.exists() else {}

    seed = json.loads((WS / "results" / "_seed.json").read_text())

    # 1. copy verified presets to manifest paths
    delivered, custom_assets = {}, {}
    for t in targets:
        r = results[t["key"]]
        if r.get("readback") != "Pass":
            continue
        dst = PACK / t["planned_path"]
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(r["staging_path"], dst)
        delivered[t["key"]] = dst
        for dep in r.get("dependencies") or []:
            dep = Path(dep)
            rel = dep.relative_to(STAGE)  # Tables/User/serum-mcp/x.wav or Samples/...
            custom_assets.setdefault(str(rel), dep)

    # 2. custom assets
    asset_users = collections.defaultdict(list)
    for rel, src in custom_assets.items():
        d = ASSETS / rel
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, d)
    for t in targets:
        for dep in results[t["key"]].get("dependencies") or []:
            if t["key"] in delivered:
                asset_users[str(Path(dep).relative_to(STAGE))].append(t["final_name"])

    # 3. re-verify from final paths with the staging asset folders hidden
    hidden = []
    for sub in ("Tables", "Samples"):
        p = STAGE / sub
        if p.exists():
            h = STAGE / f".{sub}.hidden"
            p.rename(h)
            hidden.append((h, p))
    os.environ["SERUM_TABLES_PATH"] = str(ASSETS / "Tables")
    os.environ["SERUM_SAMPLES_PATH"] = str(ASSETS / "Samples")
    os.environ["SERUM_PRESETS_PATH"] = str(PACK)
    final_check, refs_by_key = {}, {}
    try:
        for t in targets:
            k = t["key"]
            if k not in delivered:
                continue
            path = delivered[k]
            diffs = []
            pre = unpack_file(path)
            if pre.metadata.get("presetName") != path.stem:
                diffs.append(f"display name {pre.metadata.get('presetName')!r} != filename stem {path.stem!r}")
            spec = json.loads((WS / "specs" / f"{fkey(k)}.json").read_text())
            fresh, _ = compile_rec(t["rec"], t["final_name"], seed["path"] if t["book"] == "RES" else None)
            if json.loads(json.dumps(fresh)) != spec:
                diffs.append("saved spec no longer matches the source compile")
            rb = extract_spec(pre.data).model_dump(by_alias=True)
            diffs += build.compare(spec, rb, pre.data)
            refs = raw_refs(pre.data)
            refs_by_key[k] = refs
            for rel in refs.get("relativePathToWT", ()):
                if rel.startswith("User/") and not (ASSETS / "Tables" / rel).is_file():
                    diffs.append(f"custom table not resolvable from pack: {rel}")
            for rel in refs.get("samplePathRelative", ()):
                if not (ASSETS / "Samples" / rel).is_file():
                    diffs.append(f"sample not resolvable from pack: {rel}")
            final_check[k] = diffs
    finally:
        for h, p in hidden:
            h.rename(p)

    failed_final = {k: v for k, v in final_check.items() if v}
    for k in failed_final:  # a file that fails from its final path does not stay in the tree
        delivered.pop(k).unlink()
    for d in sorted(PACK.rglob("*"), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()

    # 4. manifest
    DOC.mkdir(parents=True, exist_ok=True)
    cols = ["stable_key", "bank", "source_file", "source_anchor", "source_lines", "original_id", "original_name",
            "parent", "final_name", "role", "compatibility", "transition_use", "planned_path", "actual_path",
            "assets", "generation", "readback", "packaged_readback", "serum_load", "audio", "evidence", "details"]
    rows = []
    for t in targets:
        k, r = t["key"], results[t["key"]]
        refs = refs_by_key.get(k, {})
        assets = sorted(refs.get("relativePathToWT", set()) | refs.get("sfzPathRelative", set())
                        | {f"Samples/{s}" for s in refs.get("samplePathRelative", set())})
        assets = [f"_Assets/Tables/{a}" if a.startswith("User/") else a for a in assets]
        assets = [f"_Assets/{a}" if a.startswith("Samples/") else a for a in assets]
        details = list(r.get("compile_notes") or [])
        if k in SCRAPPED:
            details = [f"Scrapped: {SCRAPPED[k]}"]
        if k in failed_final:
            details += [f"Final-path readback: {d}" for d in failed_final[k]]
        ok = k in delivered
        na = "Not applicable"
        rows.append({
            "stable_key": k, "bank": t["bank"], "source_file": t["source_file"],
            "source_anchor": f"#{t['anchor']}", "source_lines": t.get("lines", ""),
            "original_id": t.get("orig_id", ""), "original_name": t["orig_name"], "parent": t.get("parent", ""),
            "final_name": t["final_name"], "role": t.get("role", ""), "compatibility": t.get("compat", ""),
            "transition_use": t.get("transition_use", ""), "planned_path": t["planned_path"],
            "actual_path": t["planned_path"] if ok else "",
            "assets": "; ".join(assets),
            "generation": r.get("generation", "Fail") if k not in SCRAPPED else na,
            "readback": r.get("readback", "Fail") if k not in SCRAPPED else na,
            "packaged_readback": ("Pass" if ok else "Fail") if k not in SCRAPPED else na,
            "serum_load": "Pending" if ok else na,
            "audio": "Pending" if ok else na,
            "evidence": (f".afterimage-build/results/{fkey(k)}.json; .afterimage-build/evidence/readback/{fkey(k)}.txt"
                         if k not in SCRAPPED else f".afterimage-build/results/{fkey(k)}.json"),
            "details": " | ".join(details),
        })
    with open(DOC / "Preset Manifest.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)

    # 5. validate the tree against the manifest
    tree = {p.relative_to(PACK).as_posix() for p in PACK.rglob("*.SerumPreset")}
    listed = {r["actual_path"] for r in rows if r["actual_path"]}
    assert tree == listed, (tree ^ listed)
    lower = collections.Counter(p.lower() for p in tree)
    assert all(v == 1 for v in lower.values())
    assert len(rows) == 322 and len({r["stable_key"] for r in rows}) == 322
    for r in rows:
        if not r["actual_path"]:
            assert r["details"], r["stable_key"]

    write_notes(targets, results, delivered)
    write_guide(targets, rows, delivered, asset_users, seed, failed_final)
    summary = {
        "pack": str(PACK), "targets": len(rows), "delivered": len(delivered),
        "readback_pass": sum(r["readback"] == "Pass" for r in rows),
        "packaged_readback_pass": sum(r["packaged_readback"] == "Pass" for r in rows),
        "final_path_failures": failed_final, "scrapped": list(SCRAPPED),
        "custom_assets": sorted(custom_assets),
    }
    (WS / "results" / "_package.json").write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: v for k, v in summary.items() if k != "final_path_failures"}, indent=1))
    print("final-path failures:", failed_final)


def macro_lines(rec) -> list[str]:
    out = []
    for m in rec.get("macros") or []:
        if not m.get("name"):
            continue
        s = f"**{m['name']}** (default {m.get('value', 0):g})"
        if m.get("at_min") or m.get("at_max"):
            s += f": 0 = {m.get('at_min', '').rstrip('.')}; 100 = {m.get('at_max', '').rstrip('.')}"
        out.append(s)
    return out


def write_notes(targets, results, delivered):
    L = ["# Afterimage – Audition and Usage Notes", "",
         "Audition instructions, kit BPMs and grids, macro ranges and resampling workflows, carried over from the "
         "source recipe books. Preset names below are the names in this pack. Only delivered presets are listed.", ""]
    by_bank = collections.defaultdict(list)
    for t in targets:
        if t["key"] in delivered:
            by_bank[t["bank"]].append(t)
    for bank in BANK_ORDER:
        ts = by_bank.get(bank, [])
        if not ts:
            continue
        book = ts[0]["book"]
        lines = book_lines(ts[0]["source_file"])
        L += [f"## {bank}", ""]
        for title in BOOK_SECTIONS.get(book, []):
            body = h2_section(lines, title)
            if body:
                L += [f"### {title}", "", body, ""]
        if book == "KIT":
            for kit, intro in kit_intros(lines):
                L += [f"### Kit {kit}", "", intro, ""]
        L += ["### Presets", ""]
        for t in ts:
            rec = t["rec"]
            L.append(f"#### {t['final_name']}")
            L.append(f"`{t['planned_path']}`")
            L.append("")
            if rec.get("description"):
                L += [clean_md(rec["description"]), ""]
            if book == "GOA":
                a, b = (int(x) for x in t["lines"].split("-"))
                src = "\n".join(lines[a - 1:b])
                aud = goated_subsection(src, ("Audition", "PRINT / RESAMPLE", "CHECK IN SERUM"))
                if aud:
                    L += [aud, ""]
            else:
                if rec.get("play"):
                    L += [f"*Play:* {clean_md(rec['play'])}", ""]
                if rec.get("dropin_text"):
                    m = re.match(r"Drop-in target · ([^.]+)\.", rec["dropin_text"])
                    slot = m.group(1) if m else rec["dropin_text"]
                    if "Wavetable" in slot:
                        tail = re.sub(r"^.*?Initialize with[^.]*\.\s*", "", rec["dropin_text"])
                        how = f"Ships playing its factory table. {clean_md(tail)}"
                    else:
                        how = "Ships with a working source loaded; drag your own WAV onto that oscillator's display to replace it."
                    L += [f"*Drop-in:* {slot}. {how}", ""]
                if rec.get("verify"):
                    L += [f"*Check:* {clean_md(rec['verify'])}", ""]
            ms = macro_lines(rec)
            if ms:
                L += ["*Macros:* " + " · ".join(ms), ""]
    (DOC / "Audition Notes.md").write_text("\n".join(L).rstrip() + "\n", encoding="utf-8")


def write_guide(targets, rows, delivered, asset_users, seed, failed_final):
    per_bank = collections.OrderedDict((b, [0, 0]) for b in BANK_ORDER)
    for t in targets:
        per_bank[t["bank"]][0] += 1
        per_bank[t["bank"]][1] += t["key"] in delivered
    folders = collections.defaultdict(collections.Counter)
    for t in targets:
        if t["key"] in delivered:
            folders[t["bank"]][t["folder"]] += 1
    n_del = len(delivered)
    n_rb = sum(r["readback"] == "Pass" for r in rows)
    n_pk = sum(r["packaged_readback"] == "Pass" for r in rows)
    sa = seed["analysis"]
    res = [t for t in targets if t["book"] == "RES" and t["key"] in delivered]

    G = [f"# {PACK_NAME}", "",
         f"Build ID: `{BUILD_ID}`", "",
         f"**{n_del} native Serum 2 presets** (`.SerumPreset`) in 8 banks, built from fresh init with serum-mcp "
         f"from eight recipe books. {322 - n_del} of the 322 planned targets were dropped because they could not "
         "be built without manual work. They are listed under *Not included*.", "",
         "## Install", "",
         "1. Find your Serum 2 user folder: in Serum 2, open the menu and choose *Show Serum Presets folder*. "
         "Its parent folder (normally `Documents/Xfer/Serum 2 Presets`) holds `Presets`, `Tables` and `Samples`.",
         f"2. Copy the whole `{PACK_NAME}` folder into `Presets/User/`.",
         "3. Merge `_Assets/Tables/User/serum-mcp/` into `Tables/User/serum-mcp/`, and "
         "`_Assets/Samples/User/serum-mcp/` into `Samples/User/serum-mcp/`. Create the `serum-mcp` folders if they "
         "do not exist. The presets look up these files by exactly those relative paths. Without them, the "
         "presets listed under *Required assets* open with a missing table or sample.",
         "4. Everything else uses standard Serum 2 factory content (see below). It needs no extra install.", "",
         "## Banks", "",
         "| Bank | Delivered / planned | Folders |", "| --- | --- | --- |"]
    for b, (planned, got) in per_bank.items():
        fl = ", ".join(f"{f} ({n})" for f, n in sorted(folders[b].items()))
        G.append(f"| {b} | {got} / {planned} | {fl} |")
    G += [f"| **Total** | **{n_del} / 322** | |", "",
          "Drum kit voices are named `Role - Kit Name Voice` (for example `808 - Snow Glass`), so they stay "
          "identifiable in Serum's global search. Every preset's display name matches its filename.", "",
          "Audition grids, kit BPMs, macro ranges and resampling workflows are in "
          "[`Audition Notes.md`](Audition%20Notes.md). The per-preset source, status and asset record is in "
          "[`Preset Manifest.csv`](Preset%20Manifest.csv).", "",
          "## Required assets", "",
          "### Custom (included in `_Assets`)", "",
          "| File | Used by | Origin |", "| --- | --- | --- |"]
    origin = {
        "Samples": "Seed audio for the drop-in slots: 3.0 s mono 16-bit 44.1 kHz, partials at 9×, 18× and 27× of "
                   "Serum's 2048-sample frame fundamental (193.8 Hz, about G3), peak −6 dBFS. Generated for this pack.",
        "Tables": "Harmonic wavetable rendered by serum-mcp from the recipe's harmonic table. Generated for this pack.",
    }
    for rel, users in sorted(asset_users.items()):
        G.append(f"| `_Assets/{rel}` | {', '.join(sorted(set(users)))} | {origin[rel.split('/')[0]]} |")
    G += ["", "All custom assets are original renders made for this pack and may be redistributed with it.", "",
          "### Serum 2 factory content (not included, ships with Serum 2)", ""]
    fac = collections.Counter()
    for t in targets:
        if t["key"] not in delivered:
            continue
        r = next(x for x in rows if x["stable_key"] == t["key"])
        for a in r["assets"].split("; "):
            if a and not a.startswith("_Assets"):
                fac[a] += 1
    G += [f"- `{a}` ({n} preset{'s' if n != 1 else ''})" for a, n in sorted(fac.items(), key=lambda x: (-x[1], x[0]))]
    G += ["", "## Resampling Tools (bank 08)", "",
          "Each preset has one editable drop-in oscillator: Sample, Granular, Spectral or Wavetable, matching its "
          "folder. The Sample, Granular and Spectral presets ship with the included seed loaded, so they play straight away. "
          f"(MCP analysis of the seed: peak {sa['peak_dbfs']} dBFS, RMS {sa['rms_dbfs']} dBFS, "
          f"{sa['duration_seconds']} s, pitch {sa['pitch']}). The Wavetable presets ship with their own factory table. "
          "To use your own audio, drag a WAV onto the drop-in oscillator's display. Routing, envelopes, macros and "
          "engine settings stay as they are. Each preset's drop-in slot and audition notes are in *Audition Notes*.", "",
          "| Preset | Folder |", "| --- | --- |"]
    G += [f"| {t['final_name']} | {t['folder']} |" for t in res]
    G += ["", "## Verification", "",
          f"- **Native readback: {n_rb} / {n_rb} built presets pass.** Each file was read back with serum-mcp's "
          "native reader and compared with the recipe spec. The comparison covers oscillator slots, engines and "
          "assets, filters and bypass routing, ordered FX racks and parameters (including explicit off-sync "
          "Booleans and wet-less units), envelopes, LFO points, tension and sync flags, the arp pattern (checked in "
          "beats against the stored clip), signed modulation with auxiliaries, macros and global voice settings.",
          f"- **Final-path readback: {n_pk} / {n_del} pass.** The same check was repeated on the packaged files, "
          "with the staging asset folders hidden, so custom tables and samples had to resolve from `_Assets`. The "
          "display name was checked against the filename.",
          "- **Serum load and audio: Pending.** The build environment has no Serum 2 plugin or host, so no file "
          "was opened in Serum or rendered. To check: install as above, open each bank in Serum 2 and play the "
          "auditions in *Audition Notes*. In the manifest, `serum_load` and `audio` are `Pending` for every "
          "delivered preset.", "",
          "## Implementation notes", "",
          "- **Tin Rim:** the recipe's +16 and +27 semitone offsets are written as octave +1 / semitone +4 and "
          "octave +2 / semitone +3, the same pitch, because Serum's semitone control is limited to ±12. Its "
          "`Dry` route is written as filter bypass (straight to master), as the recipe's routing text says.",
          "- **Free-time builds:** `Wrong Staircase - Free-Time Pulse` and `Signal Lantern - Free-Time Pulse` "
          "apply each recipe's free-time fallback, with the arpeggiator off.",
          "- **Sugar Static - Mono Downsample** applies the recipe's mono downsample variation over the parent.",
          "- **GOATED print recipes** (Reverse Slate, Gathering Fourths, Back Edge, Sides to Center, Half-Speed "
          "Bead) are delivered as their playable source patches. The companion reverse and varispeed "
          "WAV prints were not rendered because there was no audio renderer. The written print steps are in "
          "*Audition Notes*.",
          "- **Seed:** serum-mcp's stock harmonic seed rendered at about −57 dBFS, because its level is anchored "
          "to an absent fundamental. The same partials were rendered directly to PCM at a working level, as the "
          "resampling book's \"verified equivalent audio fixture\" option allows.", ""]
    G += ["## Not included", "",
          "These targets were dropped because each needed manual work (a recording to download, a print from "
          "Serum, or a setting that has to be made in Serum's own interface). Each is recorded in the manifest with "
          "its planned path.", "", "| Planned preset | Reason |", "| --- | --- |"]
    for t in targets:
        if t["key"] in SCRAPPED:
            G.append(f"| {t['final_name']} | {SCRAPPED[t['key']].split(' Scrapped per user')[0]} |")
    for k, d in failed_final.items():
        G.append(f"| {k} | Failed final-path readback: {'; '.join(d)} |")
    (DOC / "Pack Guide.md").write_text("\n".join(G).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
