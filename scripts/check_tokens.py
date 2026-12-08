#!/usr/bin/env python3
"""Check a built CSS file against measured design tokens from a reference UI.

Usage:
    python check_tokens.py --spec spec.json --css app.css

Spec JSON (see references/spec-template.json):
    spacing      list of px values on the spacing scale, e.g. [4, 8, 16, 24]
    fontSizes    list of px values on the type scale, e.g. [14, 16, 20, 32]
    colors       list of hex colours in the palette, e.g. ["#111111", "#1F4FD8"]
    lineHeights  optional list of px values on the line-height scale

What is checked in the CSS:
    spacing      padding*, margin*, gap, row-gap, column-gap, top, right,
                 bottom, left, inset* declarations. px and rem values only
                 (rem = 16 px). Zero and percentages are always allowed.
                 Negative values are compared by size. Off-scale values WARN.
    font-size    px and rem values. Off-scale values WARN.
    line-height  px and rem values, only when the spec has lineHeights.
    colours      hex (#RGB, #RRGGBB, #RRGGBBAA) and rgb()/hsl() in any
                 declaration, including custom properties. Each distinct
                 colour that is not in the palette FAILs once. #000000 and
                 #FFFFFF are checked like any other colour: they pass only
                 when the spec lists them. Keywords (transparent,
                 currentColor, inherit, initial, unset) are not colours here.

Scoring: start at 100, deduct 2 per WARN and 10 per FAIL, floor at 0.
Exit code is always 0. Prints OK, WARN and FAIL lines and a score.
Standard library only.
"""
import argparse
import colorsys
import json
import re
import sys

ROOT_PX = 16.0
SPACING_PROPS = re.compile(
    r"^(padding|margin)(-[a-z-]+)?$"
    r"|^(row-gap|column-gap|gap|grid-gap|grid-row-gap|grid-column-gap)$"
    r"|^(top|right|bottom|left|inset|inset-inline|inset-block)(-[a-z-]+)?$"
)
LENGTH = re.compile(r"(-?\d*\.?\d+)\s*(px|rem)\b", re.IGNORECASE)
DECL = re.compile(r"([a-zA-Z-]+|--[\w-]+)\s*:\s*([^;{}]+?)\s*(?=[;}])")
HEX = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")
FUNC = re.compile(r"\b(rgba?|hsla?)\(([^()]*)\)", re.IGNORECASE)
NUM = re.compile(r"-?\d*\.?\d+")
DEDUCT = {"WARN": 2, "FAIL": 10}


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def to_px(value, unit):
    return float(value) * (ROOT_PX if unit.lower() == "rem" else 1.0)


def hex_to_norm(digits):
    if len(digits) == 3:
        digits = "".join(c * 2 for c in digits)
    return "#" + digits[:6].upper()


def func_to_hex(name, args):
    parts = NUM.findall(args)
    if len(parts) < 3:
        return None
    raw = [p for p in re.findall(r"-?\d*\.?\d+%?", args)][:3]
    if name.lower().startswith("rgb"):
        rgb = []
        for tok in raw:
            v = float(tok[:-1]) * 2.55 if tok.endswith("%") else float(tok)
            rgb.append(max(0, min(255, round(v))))
    else:
        hue = float(raw[0].rstrip("%")) % 360 / 360
        sat = float(raw[1].rstrip("%")) / 100 if raw[1].endswith("%") else float(raw[1])
        lig = float(raw[2].rstrip("%")) / 100 if raw[2].endswith("%") else float(raw[2])
        r, g, b = colorsys.hls_to_rgb(hue, max(0, min(1, lig)), max(0, min(1, sat)))
        rgb = [round(r * 255), round(g * 255), round(b * 255)]
    return "#%02X%02X%02X" % tuple(rgb)


def load_spec(path):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict):
        raise ValueError("spec must be a JSON object")
    spec = {
        "spacing": [float(v) for v in data.get("spacing", [])],
        "fontSizes": [float(v) for v in data.get("fontSizes", [])],
        "lineHeights": [float(v) for v in data.get("lineHeights", [])],
        "colors": set(),
    }
    for c in data.get("colors", []):
        m = HEX.fullmatch(str(c).strip())
        if not m:
            raise ValueError(f"spec colour is not hex: {c}")
        spec["colors"].add(hex_to_norm(m.group(1)))
    if not spec["spacing"] or not spec["fontSizes"] or not spec["colors"]:
        raise ValueError("spec needs non-empty spacing, fontSizes and colors")
    return spec


def on_scale(px, scale):
    if abs(px) < 0.01:
        return True
    return any(abs(abs(px) - s) < 0.01 for s in scale)


def fmt(px):
    return f"{px:g}px"


def check(spec, css):
    css = strip_comments(css)
    results = []  # (status, message)
    off_spacing = {}  # px -> set of props
    off_font = {}
    off_lh = {}
    colours = {}  # hex -> set of props
    n_spacing = n_font = n_lh = 0

    for prop_m in DECL.finditer(css):
        prop = prop_m.group(1).lower()
        value = prop_m.group(2)

        for m in HEX.finditer(value):
            colours.setdefault(hex_to_norm(m.group(1)), set()).add(prop)
        for m in FUNC.finditer(value):
            hx = func_to_hex(m.group(1), m.group(2))
            if hx:
                colours.setdefault(hx, set()).add(prop)

        if SPACING_PROPS.match(prop):
            for m in LENGTH.finditer(value):
                n_spacing += 1
                px = to_px(*m.groups())
                if not on_scale(px, spec["spacing"]):
                    off_spacing.setdefault(round(abs(px), 2), set()).add(prop)
        elif prop == "font-size":
            for m in LENGTH.finditer(value):
                n_font += 1
                px = to_px(*m.groups())
                if not on_scale(px, spec["fontSizes"]):
                    off_font.setdefault(round(px, 2), set()).add(prop)
        elif prop == "line-height" and spec["lineHeights"]:
            for m in LENGTH.finditer(value):
                n_lh += 1
                px = to_px(*m.groups())
                if not on_scale(px, spec["lineHeights"]):
                    off_lh.setdefault(round(px, 2), set()).add(prop)

    def group(kind, n, off, scale_name):
        if n == 0:
            results.append(("OK", f"{kind}: no values checked"))
        elif not off:
            results.append(("OK", f"{kind}: {n} values, all on the {scale_name} scale"))
        for px in sorted(off):
            props = ", ".join(sorted(off[px]))
            results.append(("WARN", f"{kind} {fmt(px)} is off the {scale_name} scale (used in {props})"))

    group("spacing", n_spacing, off_spacing, "spacing")
    group("font-size", n_font, off_font, "type")
    if spec["lineHeights"]:
        group("line-height", n_lh, off_lh, "line-height")
    else:
        results.append(("OK", "line-height: not checked (no lineHeights in spec)"))

    off_colours = [c for c in sorted(colours) if c not in spec["colors"]]
    if not colours:
        results.append(("OK", "colours: none declared in CSS"))
    elif not off_colours:
        results.append(("OK", f"colours: {len(colours)} distinct, all in the palette"))
    for c in off_colours:
        props = ", ".join(sorted(colours[c]))
        results.append(("FAIL", f"colour {c} is not in the palette (used in {props})"))
    return results


def score(results):
    total = 100
    for status, _ in results:
        total -= DEDUCT.get(status, 0)
    return max(0, total)


def main():
    ap = argparse.ArgumentParser(description="Check a built CSS file against measured "
                                 "spacing, type and colour tokens from a spec JSON.")
    ap.add_argument("--spec", required=True, help="path to the spec JSON file")
    ap.add_argument("--css", required=True, help="path to the built CSS file")
    args = ap.parse_args()
    try:
        spec = load_spec(args.spec)
        with open(args.css, encoding="utf-8") as fh:
            css = fh.read()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"Could not run check: {exc}")
        print("Score: 0/100")
        return 0

    results = check(spec, css)
    print(f"Token check: {args.css} against {args.spec}")
    print()
    for status, msg in results:
        print(f"[{status:<4}] {msg}")
    ok = sum(1 for s, _ in results if s == "OK")
    warn = sum(1 for s, _ in results if s == "WARN")
    fail = sum(1 for s, _ in results if s == "FAIL")
    print()
    print(f"OK {ok}  WARN {warn}  FAIL {fail}")
    print(f"Score: {score(results)}/100")
    return 0


if __name__ == "__main__":
    sys.exit(main())
