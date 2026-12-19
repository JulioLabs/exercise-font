"""Write the review pages: dist/explorer.html and dist/sample.html.

Both are single self-contained files (the font is embedded), so they open
straight from disk or can be sent to someone.
"""
import base64
import io
import json
from pathlib import Path

from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

from catalog import COMMON, meta

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
TPL = Path(__file__).parent / "templates"


def heading_font_b64():
    f = TTFont(Path(__file__).parent / "assets" / "ArchivoCondensed-Black.ttf", recalcTimestamp=False)
    opts = Options()
    opts.flavor = "woff2"
    opts.name_IDs = ["*"]
    sub = Subsetter(opts)
    sub.populate(text="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ·+-–/&'.,:%()#")
    sub.subset(f)
    f.flavor = "woff2"
    buf = io.BytesIO()
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def data(glyphmap):
    m = meta()
    rows = []
    for gid, info in m.items():
        rows.append({"id": gid, "cp": glyphmap.get(gid), **info})
    for gid, cp in glyphmap.items():      # drawn but not in any list
        if gid not in m:
            rows.append({"id": gid, "cp": cp, "name": gid, "group": "other", "aliases": [],
                         "equipment": "", "muscles": []})
    return rows


def write(glyphmap):
    font = base64.b64encode((DIST / "sayso-exercises.woff2").read_bytes()).decode()
    css = (DIST / "sayso-exercises.css").read_text()
    css = css.replace('url("sayso-exercises.woff2") format("woff2"), url("sayso-exercises.ttf") format("truetype")',
                      f'url(data:font/woff2;base64,{font}) format("woff2")')
    subs = {
        "/*ICONCSS*/": css,
        "HEADFONT64": heading_font_b64(),
        "/*DATA*/null": json.dumps(data(glyphmap), separators=(",", ":")),
        "/*COMMON*/null": json.dumps(COMMON),
        "/*GLYPHMAP*/null": json.dumps(glyphmap),
    }
    # dist/: self-contained copies (font inlined) that open anywhere, e.g. from the release zip
    # demo/: the same pages using the real stylesheet, ../dist/sayso-exercises.css
    demo = ROOT / "demo"
    demo.mkdir(exist_ok=True)
    targets = [
        (DIST, {"explorer.html": "explorer.html", "sample.html": "sample.html"}, True),
        (demo, {"explorer.html": "explorer.html", "sample.html": "index.html"}, False),
    ]
    for folder, names, inline in targets:
        for tpl, out in names.items():
            html = (TPL / tpl).read_text()
            for k, v in subs.items():
                if k == "/*ICONCSS*/" and not inline:
                    v = ""
                html = html.replace(k, v)
            link = "" if inline else '<link rel="stylesheet" href="../dist/sayso-exercises.css">'
            html = html.replace("<!--ICONLINK-->", link).replace("SAMPLEHREF", names["sample.html"])
            (folder / out).write_text(html)
    readme(glyphmap)
    print("wrote dist/explorer.html, dist/sample.html, demo/index.html, demo/explorer.html, README tables")


def readme(glyphmap):
    """Rewrite the generated parts of README.md: the status line and icon tables."""
    import re
    from catalog import CATALOG, HABITS, groups
    path = ROOT / "README.md"
    text = path.read_text()
    names = {e["id"]: e["name"] for e in CATALOG} | {i: h[0] for i, h in HABITS.items()}
    total = sum(len(ids) for _, ids in groups())
    lines = []
    for heading, ids in groups():
        drawn = [i for i in ids if i in glyphmap]
        if not drawn:
            continue
        lines += ["", f"**{heading.capitalize()}** ({len(drawn)} of {len(ids)})", "",
                  "| Name | Class / glyph name | Code point |", "|---|---|---|"]
        for i in drawn:
            label = names.get(i, i.replace("-", " ").capitalize())
            lines.append(f"| {label} | `{i}` | `U+{glyphmap[i]:04X}` |")
    if len(glyphmap) >= total:
        status = (f"> **Status: all {total} glyphs drawn.** The whole catalog, the common activities, "
                  "the habits and the fallbacks. New icons get new code points; existing ones never change.")
    else:
        status = (f"> **Status: {len(glyphmap)} of {total} glyphs drawn.** The rest are on the way. "
                  "New icons get new code points; existing ones never change.")
    text = re.sub(r"<!-- ICONS:START -->.*?<!-- ICONS:END -->",
                  "<!-- ICONS:START -->" + "\n".join(lines) + "\n<!-- ICONS:END -->", text, flags=re.S)
    text = re.sub(r"<!-- STATUS:START -->.*?<!-- STATUS:END -->",
                  "<!-- STATUS:START -->\n" + status + "\n<!-- STATUS:END -->", text, flags=re.S)
    path.write_text(text)


if __name__ == "__main__":
    write(json.loads((DIST / "glyphmap.json").read_text()))
