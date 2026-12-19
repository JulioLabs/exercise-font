"""Write the stroke sources: src/<id>.svg from the drawings in glyphs.py.

    python build/draw.py            # all glyphs
    python build/draw.py bench-press plank
"""
import sys
from pathlib import Path

from glyphs import GLYPHS

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"


def bbox(els):
    xs, ys = [], []
    for e in els:
        if e[0].startswith("cut"):          # removes ink, never adds any
            continue
        if e[0] == "line":
            for x, y in e[1]:
                xs += [x - 1, x + 1]; ys += [y - 1, y + 1]
        elif e[0] == "fill":
            xs += [x for x, _ in e[1]]; ys += [y for _, y in e[1]]
        elif e[0] == "arc":
            from math import cos, sin, radians
            (x, y), r, a0, a1 = e[1], e[2], e[3], e[4]
            for i in range(33):
                a = radians(a0 + (a1 - a0) * i / 32)
                px, py = x + r * cos(a), y - r * sin(a)
                xs += [px - 1, px + 1]; ys += [py - 1, py + 1]
        else:
            (x, y), r = e[1], e[2] + (0 if e[0] == "dot" else 1)
            xs += [x - r, x + r]; ys += [y - r, y + r]
    return min(xs), min(ys), max(xs), max(ys)


def shift(els, dx):
    out = []
    for e in els:
        if e[0] in ("line", "fill", "cutfill", "cut"):
            out.append((e[0], [(x + dx, y) for x, y in e[1]]) + tuple(e[2:]))
        else:
            out.append((e[0], (e[1][0] + dx, e[1][1])) + tuple(e[2:]))
    return out


def n(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def path_d(pts):
    return "M" + n(pts[0][0]) + " " + n(pts[0][1]) + "".join(f"L{n(x)} {n(y)}" for x, y in pts[1:])


def to_svg(els):
    """Elements are painted in order. The cut kinds are drawn in white (CUT): the
    outliner subtracts white shapes from everything painted before them."""
    from math import cos, sin, radians
    body = []
    for e in els:
        kind = e[0]
        if kind == "line":
            pts = e[1]
            d = "M" + n(pts[0][0]) + " " + n(pts[0][1]) + "".join(
                f"L{n(x)} {n(y)}" for x, y in pts[1:])
            body.append(f'<path d="{d}"/>')
        elif kind == "fill":
            body.append(f'<path d="{path_d(e[1])}Z" fill="currentColor" stroke="none"/>')
        elif kind == "cutfill":
            body.append(f'<path d="{path_d(e[1])}Z" fill="#fff" stroke="none"/>')
        elif kind == "cut":
            body.append(f'<path d="{path_d(e[1])}" stroke="#fff" stroke-width="{n(e[2])}"/>')
        elif kind == "cutdot":
            (x, y), r = e[1], e[2]
            body.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="#fff" stroke="none"/>')
        elif kind == "dot":
            (x, y), r = e[1], e[2]
            body.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="currentColor" stroke="none"/>')
        elif kind == "ring":
            (x, y), r = e[1], e[2]
            body.append(f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
        elif kind == "arc":
            (x, y), r, a0, a1 = e[1], e[2], e[3], e[4]
            p0 = (x + r * cos(radians(a0)), y - r * sin(radians(a0)))
            p1 = (x + r * cos(radians(a1)), y - r * sin(radians(a1)))
            large = 1 if (a1 - a0) % 360 > 180 else 0
            body.append(f'<path d="M{n(p0[0])} {n(p0[1])}A{n(r)} {n(r)} 0 {large} 0 {n(p1[0])} {n(p1[1])}"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">\n'
            '<g fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">\n'
            + "\n".join(body) + "\n</g>\n</svg>\n")


def main(ids):
    SRC.mkdir(exist_ok=True)
    for gid in ids or sorted(GLYPHS):
        fn, center = GLYPHS[gid]
        els = fn()
        x0, y0, x1, y1 = bbox(els)
        if center:
            els = shift(els, 12 - (x0 + x1) / 2)
            x0, y0, x1, y1 = bbox(els)
        if x0 < 1.99 or y0 < 1.99 or x1 > 22.01 or y1 > 22.01:
            print(f"  note: {gid} leaves the live area: {x0:.1f},{y0:.1f} - {x1:.1f},{y1:.1f}")
        (SRC / f"{gid}.svg").write_text(to_svg(els))
    print(f"drew {len(ids or GLYPHS)} glyphs into src/")


if __name__ == "__main__":
    main(sys.argv[1:])
