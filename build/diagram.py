"""Draw the construction diagram used in DESIGN.md: docs/parts.svg."""
from pathlib import Path

from parts import (figure, barbell, dumbbell, kettlebell, bench, mat, cable, machine,
                   HEAD_R, NECK, TORSO, UPPER_ARM, FOREARM, THIGH, SHIN, SHOULDER, FLOOR)
from draw import to_svg

ROOT = Path(__file__).resolve().parent.parent


def tile(els, label, x, y, s=6):
    inner = to_svg(els).split("\n", 1)[1].rsplit("</svg>", 1)[0]
    return (f'<g transform="translate({x} {y})"><rect width="{24*s}" height="{24*s}" rx="10" fill="#23272E"/>'
            f'<g transform="scale({s})" color="#F2F1EC">'
            f'<rect x="2" y="2" width="20" height="20" fill="none" stroke="#C8F53D" stroke-width="0.08" stroke-dasharray=".4 .4"/>'
            f'{inner}</g>'
            f'<text x="{12*s}" y="{24*s+20}" text-anchor="middle">{label}</text></g>')


def main():
    side, _ = figure((12, FLOOR - THIGH - SHIN))
    front, _ = figure((12, FLOOR - THIGH - SHIN), front=True,
                      arms=((-120, -100), (-60, -80)), legs=((-100, -90), (-80, -90)))
    tiles = [
        (side, "figure, side"), (front, "figure, front"),
        (barbell((12, 12)), "barbell"), (dumbbell((12, 12)), "dumbbell"),
        (kettlebell((12, 9)), "kettlebell"), (cable((12, 4), (12, 17)) + [("line", [(10, 17), (14, 17)])], "cable"),
        (machine(5, 4, 17, 0), "machine"), (bench(4, 20, 15), "bench"), (mat(), "mat / floor"),
    ]
    W, cols, s = 1100, 5, 6
    cell = 24 * s + 70
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {80 + 2*cell + 20}" '
           f'font-family="system-ui, sans-serif" font-size="14" fill="#8A8D93">',
           f'<rect width="100%" height="100%" fill="#1C1F24"/>',
           f'<text x="30" y="44" fill="#F2F1EC" font-size="22" font-weight="800">PARTS KIT · 24 grid, 2 stroke, round caps</text>']
    for i, (els, label) in enumerate(tiles):
        out.append(tile(els, label, 30 + (i % cols) * (24 * s + 66), 70 + (i // cols) * cell, s))
    out.append(f'<text x="{W-30}" y="44" text-anchor="end">head Ø{2*HEAD_R:g} · neck {NECK:g} · torso {TORSO:g} · '
               f'arm {UPPER_ARM:g}+{FOREARM:g} · leg {THIGH:g}+{SHIN:g} · shoulders ±{SHOULDER:g} (front)</text>')
    out.append("</svg>")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "parts.svg").write_text("\n".join(out))
    print("wrote docs/parts.svg")


if __name__ == "__main__":
    main()
