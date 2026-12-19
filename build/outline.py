"""Outline the stroke sources: src/<id>.svg -> svg/<id>.svg.

Strokes become filled outlines (picosvg, skia-pathops), every shape of a glyph
is merged into one path (white shapes are cut out of what is already there),
coordinates are rounded to 1/100 unit. The output has
no strokes, no transforms, one <path>.

    python build/outline.py            # all
    python build/outline.py plank
"""
import sys
from pathlib import Path

import pathops
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.svgLib.path import parse_path
from picosvg.svg import SVG

ROOT = Path(__file__).resolve().parent.parent
SRC, OUT = ROOT / "src", ROOT / "svg"
CUT = ("#fff", "#ffffff", "white")


class _Round:
    def __init__(self, pen):
        self.pen = pen

    def _r(self, pts):
        return [None if p is None else (round(p[0], 2), round(p[1], 2)) for p in pts]

    def moveTo(self, p): self.pen.moveTo(*self._r([p]))
    def lineTo(self, p): self.pen.lineTo(*self._r([p]))
    def qCurveTo(self, *p): self.pen.qCurveTo(*self._r(p))
    def curveTo(self, *p): self.pen.curveTo(*self._r(p))
    def closePath(self): self.pen.closePath()
    def endPath(self): self.pen.endPath()


def outline(src: Path) -> str:
    text = src.read_text().replace("currentColor", "#000")
    pico = SVG.fromstring(text).topicosvg()
    merged = None
    for shape in pico.shapes():
        p = pathops.Path(fillType=pathops.FillType.WINDING)
        parse_path(shape.as_path().d, p.getPen())
        p.simplify(fix_winding=True)
        op = pathops.PathOp.DIFFERENCE if shape.fill in CUT else pathops.PathOp.UNION
        merged = p if merged is None else pathops.op(merged, p, op, fix_winding=True)
    svgpen = SVGPathPen(None, ntos=lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
    merged.draw(_Round(svgpen))
    d = svgpen.getCommands()
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="24" height="24">'
            f'<path d="{d}"/></svg>\n')


def main(ids):
    OUT.mkdir(exist_ok=True)
    files = [SRC / f"{i}.svg" for i in ids] if ids else sorted(SRC.glob("*.svg"))
    for f in files:
        (OUT / f.name).write_text(outline(f))
    print(f"outlined {len(files)} glyphs into svg/")


if __name__ == "__main__":
    main(sys.argv[1:])
