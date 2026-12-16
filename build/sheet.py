"""Contact sheets, rendered from the built TTF (so they show the real font).

    python build/sheet.py             contact-sheet.png and contact-sheet-16.png
    python build/sheet.py --zoom a b  a large preview of some glyphs (for drawing)
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from catalog import groups

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
TTF = DIST / "sayso-exercises.ttf"
HEAD_FONT = Path(__file__).parent / "assets" / "ArchivoCondensed-Black.ttf"
LABEL_FONT = "DejaVuSansCondensed.ttf"

GRAPHITE, CHALK, LIME = (0x1C, 0x1F, 0x24), (0xF2, 0xF1, 0xEC), (0xC8, 0xF5, 0x3D)
MUTED = (0x8A, 0x8D, 0x93)
KIND = {"strength": (0xE0, 0x39, 0x3E), "cardio": (0x2F, 0x6F, 0xE0), "yoga": (0x1F, 0x9D, 0x55),
        "habits": (0xA7, 0x7B, 0xEA)}
PLATE = (0xD9, 0xD7, 0xCF)


def glyphmap():
    return json.loads((DIST / "glyphmap.json").read_text())


def icon(draw, xy, cp, px, fill):
    f = ImageFont.truetype(str(TTF), px)
    draw.text(xy, chr(cp), font=f, fill=fill, anchor="ls" if False else None)


def render_icon(cp, px, fill, bg, scale=1):
    """One glyph in a px-by-px box, exactly as a browser would place it."""
    f = ImageFont.truetype(str(TTF), px * scale)
    im = Image.new("RGB", (px * scale, px * scale), bg)
    d = ImageDraw.Draw(im)
    # font box: ascent 960 / 1024 of the em above the baseline
    d.text((0, round(px * scale * 960 / 1024)), chr(cp), font=f, fill=fill, anchor="ls")
    return im


def sheet(sizes, out, cell_w, title):
    gm = glyphmap()
    hf = ImageFont.truetype(str(HEAD_FONT), 34)
    sf = ImageFont.truetype(str(HEAD_FONT), 22)
    lf = ImageFont.truetype(LABEL_FONT, 12)
    pad, cols = 32, 8
    big = max(sizes)
    cell_h = big + 34
    rows = []
    for cat, ids in groups():
        ids = [i for i in ids if i in gm]
        if ids:
            rows.append((cat, ids))
    height = pad + 60 + sum(44 + ((len(ids) + cols - 1) // cols) * cell_h for _, ids in rows) + pad
    width = pad * 2 + cols * cell_w
    im = Image.new("RGB", (width, height), GRAPHITE)
    d = ImageDraw.Draw(im)
    d.text((pad, pad), title.upper(), font=hf, fill=CHALK)
    d.text((width - pad, pad + 12), f"{len(gm)} GLYPHS", font=sf, fill=LIME, anchor="ra")
    y = pad + 60
    for cat, ids in rows:
        colour = KIND.get(cat.split(":")[0], PLATE)
        d.text((pad, y + 8), cat.upper(), font=sf, fill=colour)
        y += 44
        for n, gid in enumerate(ids):
            cx = pad + (n % cols) * cell_w
            cy = y + (n // cols) * cell_h
            x = cx
            for s in sizes:
                im.paste(render_icon(gm[gid], s, CHALK, GRAPHITE), (x, cy + (big - s)))
                x += s + 12
            d.text((cx, cy + big + 8), gid, font=lf, fill=MUTED)
        y += ((len(ids) + cols - 1) // cols) * cell_h
    im.save(out, optimize=False)
    print(f"wrote {out.name}")


def zoom(ids):
    """A preview grid: each glyph big (on the 24 grid), at 24 px and at 16 px."""
    gm = glyphmap()
    ids = [i for i in (ids or list(gm)) if i in gm]
    S, cols = 120, 6
    cw, ch = S + 70, S + 34
    rows = (len(ids) + cols - 1) // cols
    im = Image.new("RGB", (cols * cw + 20, rows * ch + 20), GRAPHITE)
    d = ImageDraw.Draw(im)
    lf = ImageFont.truetype(LABEL_FONT, 12)
    for n, gid in enumerate(ids):
        x, y = 20 + (n % cols) * cw, 14 + (n // cols) * ch
        im.paste(render_icon(gm[gid], S, CHALK, (0x2A, 0x2E, 0x35)), (x, y))
        im.paste(render_icon(gm[gid], 24, CHALK, GRAPHITE), (x + S + 8, y))
        im.paste(render_icon(gm[gid], 16, CHALK, GRAPHITE), (x + S + 8, y + 34))
        d.text((x, y + S + 3), gid, font=lf, fill=MUTED)
    out = ROOT / ".zoom.png"
    im.save(out)
    print(out)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--zoom":
        zoom(sys.argv[2:])
    else:
        sheet([48], ROOT / "contact-sheet.png", 150, "Sayso exercises · 48 px")
        sheet([24, 16], ROOT / "contact-sheet-16.png", 150, "Sayso exercises · 24 + 16 px")
