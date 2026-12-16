"""Shared helpers: markdown table parsing, value coercion, anchors."""
from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

WS = Path(__file__).resolve().parents[1]
SRC = WS / "sources"

KV_RE = re.compile(r"`([A-Za-z_][A-Za-z_0-9]*)=([^`]*)`")
POINT_RE = re.compile(r"\(\s*([-+]?\d*\.?\d+)\s*,\s*([-+]?\d*\.?\d+)\s*(?:,\s*([-+]?\d*\.?\d+)\s*)?\)")
NUM_RE = re.compile(r"^[-+−]?\d*\.?\d+(?:[eE][-+]?\d+)?$")


def coerce(v: str):
    """Literal recipe value -> python. Booleans stay booleans, numbers become
    floats, quoted strings are unquoted, None/null -> None."""
    s = v.strip().strip('"').strip("'").replace("−", "-")
    low = s.lower()
    if low == "true":
        return True
    if low == "false":
        return False
    if low in ("none", "null", "-", "—", ""):
        return None
    if NUM_RE.match(s):
        return float(s)
    if s.startswith("[") and s.endswith("]"):
        try:
            return json.loads(s)
        except Exception:
            return s
    return s


def kvs(text: str) -> dict:
    return {k: coerce(v) for k, v in KV_RE.findall(text)}


def table_rows(lines: list[str]) -> list[list[str]]:
    """Parse the first markdown table found in ``lines`` into body rows
    (header and separator dropped)."""
    rows = []
    started = False
    for ln in lines:
        if ln.startswith("|"):
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            if not started:
                started = True
                header = cells
                continue
            if all(set(c) <= set("-: ") for c in cells):
                continue
            rows.append(cells)
        elif started:
            break
    return rows


def strip_md(s: str) -> str:
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("`", "").replace("&amp;", "&").replace("&emsp;", " ")
    return re.sub(r"\s+", " ", s).strip()


def github_anchor(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def points(text: str, default_tension: float = 0.5) -> list[dict]:
    pts = []
    for x, y, t in POINT_RE.findall(text):
        pts.append({"x": float(x), "y": float(y), "tension": float(t) if t else default_tension})
    return pts


def safe_name(name: str) -> str:
    """Filesystem- and serum-mcp-slug-safe preset name (the generator keeps
    only [A-Za-z0-9 _-]); normalize accents and punctuation first so the
    display name and filename stem match exactly."""
    n = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    n = n.replace("&", "and").replace("/", "-").replace("+", " plus ")
    n = re.sub(r"[’'`]", "", n)
    n = re.sub(r"[,.:;!?()\[\]{}]", " ", n)
    n = re.sub(r"[^A-Za-z0-9 _\-]", "", n)
    n = re.sub(r"\s+", " ", n).strip(" -")
    return n


def section(lines: list[str], start_label: str, stop_labels: tuple[str, ...]) -> list[str]:
    """Lines after a bold label like **Oscillators** until the next bold
    section label in stop_labels (prefix match)."""
    out, on = [], False
    for ln in lines:
        if not on:
            if ln.startswith(start_label):
                on = True
                rest = ln[len(start_label):]
                if rest.strip():
                    out.append(rest)
            continue
        if any(ln.startswith(s) for s in stop_labels):
            break
        out.append(ln)
    return out
