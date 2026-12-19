# CLAUDE.md: SaysoExercises icon font

This repo holds an icon font of exercise pictograms (stick figures on a 24-unit grid) for the
Sayso workout log. The public repo is https://github.com/JulioLabs/exercise-font. The font is
licensed under OFL 1.1 and the code under MIT. The original brief is
`~/Work/sayso-exercise-icon-font-prompt.md`.

## State (v0.4.0, 2026-12-19)

- 276 glyphs, all drawn: 183 catalog exercises, 42 common activities, 41 habits, 10 fallbacks.
- Font categories: strength, yoga, cardio, mobility, sport, dance, **combat** and **habits**. Combat was
  added in v0.3.0: boxing, judo, bjj, jujitsu, aikido, kung-fu, capoeira, krav-maga, kendo,
  fencing, sumo, punching-bag and others.
- Habits (2026-12-19): 28 to build, 13 to quit. The ones to quit are named `no-*` and struck
  through. The wording matches the Sayso app ("Not smoking", "No sugar").
- Releases on GitHub:
  - v0.1.0: the first 12 glyphs.
  - v0.2.0: all categories, plus per-category fonts.
  - v0.3.0: the combat category.
  - v0.3.1: redrawn weak icons.
  - v0.4.0: the habits category.
- Still weak, worth another pass: good-morning, arnold-press, cat-cow, capoeira, hack-squat,
  cable-crunch.

## Hard rules

- **Code points are permanent.** `codepoints.json` (repo root) is the source of truth. New
  glyphs get the next free PUA code point (from U+E000), assigned automatically by
  `build/build.py`. Never renumber, reuse or delete an entry. A removed glyph stays reserved.
- **Builds are reproducible.** Timestamps are pinned (EPOCH in build.py; zips use `touch -t`).
  After changes, check:
  - `md5sum dist/*.* dist/categories/* > /tmp/a.md5`
  - `rm -rf dist`
  - `./build.sh`
  - `md5sum -c --quiet /tmp/a.md5`
- **Drawings are original.** Do not copy other icon sets. Do not recreate existing brands.
- **The sport font keeps** the 9 combat icons it had in v0.2.0 (`SPORT_KEEPS` in catalog.py),
  so no upgrade removes an icon.
- Commit, push, tag and release only when the user approves that step. End commit messages with the Co-Authored-By line.

## Setup

```sh
python3 -m venv .venv && .venv/bin/pip install -r build/requirements.lock
```

Playwright is available only in the system `python3`, not in the venv. Use it for page
checks: no console errors, and `document.fonts.check('24px SaysoExercises')`.

## Pipeline

| Step | File | Output |
|---|---|---|
| Pose DSL to stroke SVG | `build/draw.py` | `src/<id>.svg` (stroke 2, round caps) |
| Strokes to filled outlines | `build/outline.py` (picosvg + iterative pathops union) | `svg/<id>.svg` |
| Font, CSS, maps, pages | `build/build.py` (+ `pages.py`) | `dist/`, `dist/categories/`, `demo/`, README tables |
| Contact sheets | `build/sheet.py` | `contact-sheet.png`, `contact-sheet-16.png` |
| Parts diagram | `build/diagram.py` | `docs/parts.svg` |
| Release assets | `build/release.sh` | `release/` (git-ignored) |

- `./build.sh` runs the full build.
- While drawing, use `build/dev.sh <id> <id> ...`. It draws, outlines and builds, then writes a
  6-column preview to `.zoom.png`. Read that image to judge the glyphs.
- The `draw.py` notes "leaves the live area" are fine unless a coordinate falls below 0.5 or
  above 23.5.

## Where glyphs live

- `build/parts.py`: proportions and the kit.
  - Proportions: HEAD_R 1.8, NECK 2.6, TORSO 4.4, UPPER_ARM 3.4, FOREARM 3.3, THIGH/SHIN 3.4,
    FLOOR 21.
  - Figures: `figure(hip, torso, arms, legs, head, bend, front)`. Angles are absolute
    (0 = right, 90 = up). A limb can be `("to", (x, y), ±1)` for IK.
  - Equipment: `barbell` (bar across the picture with two plates), `plate_side` (ring, bar
    end-on), `dumbbell`, `kettlebell`, `bench`, `mat`, `box`, `chevron` (motion mark), `cable`,
    etc.
- `build/glyphs.py`: the GLYPHS registry, the `@glyph("id")` decorator, the first 12 glyphs and
  the fallbacks (`category-*`, `custom-exercise`). It imports the category files at the bottom.
- `build/glyphs_strength.py`, `build/glyphs_yoga.py` and `build/glyphs_other.py` (cardio,
  mobility, sport, dance, combat, common activities) each have their own helpers.
  `glyphs_other.py` has `ball`, `racket`, `paddle`, `gloves`, `stopwatch`, `mirror` and
  `couple` (two dancers or fighters).
- `build/glyphs_habits.py`: habits, drawn as objects. `no(els)` adds the slash. Shape helpers:
  `solid`, `outline`, `rect`, `bez`, `oval`, `heart`, `leaf`, `drop`.
- Element kinds: `line`, `dot`, `ring`, `arc`, `fill` (polygon), and the cut-outs `cut` (line with
  a width), `cutdot` and `cutfill`. Elements apply in order: a cut removes what came before it.
  Cuts are white in `src/`, and `outline.py` subtracts white shapes.
- `build/catalog.py`:
  - `CATALOG` comes from `data/exercises.json`, a copy from `~/Work/fitness-tracker`.
  - `COMMON` maps a kind to its common activities, including `"combat"`.
  - Also: `FALLBACKS`, `ORDER` (catalog categories), `FONT_ORDER` (+ combat, habits), `SPORT_KEEPS`,
    `HABITS` (name, build/quit, aliases), `HABITS_ALSO`,
    `categories()` (ids per category font), `groups()` (contact-sheet sections), `meta()`
    (explorer data) and `NAMES` (display-name overrides).
- When you script edits to glyph files, replace only from one `@glyph(` to the next. Helper
  `def`s often sit between glyphs and are easy to delete by accident.
- A glyph must be legible at 16 px. Keep figures in the 2–22 live area. Keep equipment clear of
  the head.

## Adding a glyph or category

1. Add the id to `data/exercises.json` (catalog) or to `COMMON` in `catalog.py`. Write
   `@glyph("id")` in the right glyphs file.
2. Run `build/dev.sh id` and look at `.zoom.png`. Iterate.
3. For a new font category, update:
   - `FONT_ORDER` and `categories()`;
   - the `GROUPS` and fallback list in `build/templates/explorer.html` (and the lookup's
     excluded groups);
   - a `category-<name>` fallback glyph;
   - the README "One category only" table.
4. Run `./build.sh`, then the reproducibility check.

## Releasing

1. Bump `VERSION` in `build/build.py`.
2. Replace the `@vX.Y.Z` CDN tag in `README.md` and `build/templates/sample.html`.
3. Run `./build.sh`.
4. Commit, push, then `git tag vX.Y.Z && git push origin vX.Y.Z`.
5. Run `build/release.sh`.
6. Run `gh release create vX.Y.Z -R JulioLabs/exercise-font --title ... --notes-file ... release/*`.
7. Check `https://github.com/JulioLabs/exercise-font/releases/latest/download/<file>` returns 200.

Release assets:
- `sayso-exercises.{ttf,woff2,css}`, `glyphmap.json` and `codepoints.json`;
- `sayso-exercises.zip` (everything, plus explorer, sample and OFL);
- one `sayso-exercises-<category>.zip` per category. Each has its own family name,
  `SaysoExercises<Category>`, the same code points and the same `.sx-*` classes.

## Generated files: do not hand-edit

- `dist/`, `demo/*.html`, `src/` and `svg/`.
- The README sections between `<!-- STATUS:START/END -->` and `<!-- ICONS:START/END -->`.

Edit the templates in `build/templates/` and the generators instead. `DESIGN.md` holds the
drawing rules.
