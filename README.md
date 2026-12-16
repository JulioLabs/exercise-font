# Sayso Exercises: an icon font of workout pictograms

An open icon font with **one pictogram per exercise**: bench press, squat,
deadlift, crow pose, running, swimming and more. You use it like Font Awesome,
addressing each icon by name, in a web page, a React Native / Expo app, or
anything else that can load a TTF or WOFF2.

![The glyphs at 48 px](contact-sheet.png)

- **One family.** Every icon is built from the same figure (head, torso, limbs)
  and the same equipment parts. The drawing rules are in [DESIGN.md](DESIGN.md).
- **One colour.** Each glyph takes the colour of the surrounding text, so it
  works on dark and light backgrounds.
- **Stable names and code points.** An icon keeps its code point forever
  (Private Use Area, from U+E000).
- **Free to use.** The font is under the SIL Open Font License 1.1 and the code under MIT.

> **Status: 20 glyphs**: the first 12 exercises plus 8 fallback icons. About
> 200 more are planned: the full strength, yoga, cardio, mobility, sport and
> dance catalog, and common activities (padel, boxing, tango…). New icons will
> get new code points, and existing ones won't change.

## Try the demo

The [`demo/`](demo) folder has two pages. Open them straight from disk after
cloning; they load the real `dist/sayso-exercises.css`:

- **[`demo/index.html`](demo/index.html)**: how to use the font. It shows a
  workout screen with icons in activity colours, icons inside a sentence, dark
  ink on paper, the fallback order in action, and copyable web, React Native
  and lookup snippets.
- **[`demo/explorer.html`](demo/explorer.html)**: every icon in one place. You can
  search by name or alias, filter by category, change size and colour, switch
  to a light background, mirror icons, see a 24-grid close-up, copy snippets,
  and try the lookup order on any exercise name.

```sh
git clone https://github.com/JulioLabs/exercise-font.git
open exercise-font/demo/index.html        # macOS; xdg-open on Linux, start on Windows
```

Self-contained copies (with the font embedded) are in every release zip as
`sample.html` and `explorer.html`.

## Download

Every [release](https://github.com/JulioLabs/exercise-font/releases) has the
font files attached. These links always point to the latest release:

| File | What it's for |
|---|---|
| [`sayso-exercises.woff2`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises.woff2) | web font (smallest) |
| [`sayso-exercises.ttf`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises.ttf) | apps, React Native, desktop |
| [`sayso-exercises.css`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises.css) | `@font-face` plus a `.sx-<name>` class per icon |
| [`glyphmap.json`](https://github.com/JulioLabs/exercise-font/releases/latest/download/glyphmap.json) | `{ "bench-press": 57345, … }`, decimal (for `@expo/vector-icons`) |
| [`codepoints.json`](https://github.com/JulioLabs/exercise-font/releases/latest/download/codepoints.json) | the same in hex, the permanent record |
| [`sayso-exercises.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises.zip) | all of the above, the explorer and the licence |

From a script:

```sh
curl -LO https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises.zip
unzip sayso-exercises.zip -d sayso-exercises
```

Open `explorer.html` from the zip to browse every icon. You can search it,
change size and colour, mirror icons, and copy ready-made snippets.

## Use it on the web

### From a CDN, no download

```html
<link rel="stylesheet"
      href="https://cdn.jsdelivr.net/gh/JulioLabs/exercise-font@v0.1.0/dist/sayso-exercises.css">

<i class="sx sx-bench-press"></i> Bench press
```

Pin the version tag (`@v0.1.0`) so an update never changes your page by surprise.

### Self-hosted

Put `sayso-exercises.css`, `sayso-exercises.woff2` and `sayso-exercises.ttf`
in the same folder (the CSS loads the fonts by relative path):

```html
<link rel="stylesheet" href="/fonts/sayso-exercises.css">

<i class="sx sx-running"></i>
<i class="sx sx-warrior-2 sx-flip"></i>   <!-- mirrored -->
<p>Then a <i class="sx sx-text sx-running"></i> 5 km run.</p>   <!-- inside text -->
<i class="sx sx-plank" style="color:#E0393E; font-size:32px"></i>
```

- The icon takes `color` and `font-size` from its context, like text.
- `.sx-flip` mirrors an icon horizontally, for example for the other side of a yoga pose.
- `.sx-text` sizes an icon to match capital letters and centres it on the line
  when it sits inside a sentence.
- Icons are decorative. Put the exercise name next to them, and add
  `aria-hidden="true"` if your markup needs it.

### Without the CSS

Each icon is just a character, so you can use the code point directly:

```css
@font-face { font-family: "SaysoExercises"; src: url(sayso-exercises.woff2) format("woff2"); }
.squat::before { font-family: "SaysoExercises"; content: "\e000"; }
```

## Use it in React Native / Expo

Copy `sayso-exercises.ttf` and `glyphmap.json` into your app, for example
into `assets/fonts/`:

```ts
import { createIconSet } from '@expo/vector-icons';
import glyphMap from './assets/fonts/glyphmap.json';

export const ExerciseIcon = createIconSet(
  glyphMap,
  'SaysoExercises',
  require('./assets/fonts/sayso-exercises.ttf'),
);

// <ExerciseIcon name="bench-press" size={24} color="#E0393E" />
// mirrored: <ExerciseIcon name="warrior-2" size={24} style={{ transform: [{ scaleX: -1 }] }} />
```

With plain React Native (no Expo), `react-native-vector-icons` has the same
`createIconSet(glyphMap, fontFamily, fontFile)`. Link the TTF the way you link
any custom font.

### Picking an icon for any exercise name

Not every exercise will have its own icon. This is the lookup order we
recommend: the exact id, then a known activity word in the name, then the
category fallback, then a generic icon:

```ts
import glyphMap from './glyphmap.json';

const has = (name?: string) => !!name && name in glyphMap;
const ACTIVITY_WORDS = ['table-tennis', 'muay-thai', 'padel', 'boxing', 'tango' /* … */];

export function exerciseIcon(ex: { id?: string; name: string; category: string }) {
  const text = ` ${ex.name.toLowerCase()} `;
  const word = ACTIVITY_WORDS.find(w => text.includes(` ${w.replace(/-/g, ' ')} `));
  return [ex.id, word, `category-${ex.category}`, 'custom-exercise'].find(has);
}
```

## Use it anywhere else

Flutter, SwiftUI, Android, Figma, Keynote and so on: install or bundle
`sayso-exercises.ttf`, select the font family **SaysoExercises**, and type the
icon's character (`U+E000` …). `codepoints.json` tells you which character
each icon is.

## Icons

**Exercises**

| Icon | Name | Code point |
|---|---|---|
| back squat | `back-squat` | `U+E000` |
| bench press | `bench-press` | `U+E001` |
| crow pose | `crow-pose` | `U+E002` |
| cycling | `cycling` | `U+E003` |
| deadlift | `deadlift` | `U+E004` |
| downward dog | `downward-dog` | `U+E005` |
| overhead press | `overhead-press` | `U+E006` |
| plank | `plank` | `U+E007` |
| pull-up | `pull-up` | `U+E008` |
| running | `running` | `U+E009` |
| swimming | `swimming` | `U+E00A` |
| warrior II | `warrior-2` | `U+E00B` |

**Fallbacks**: for exercises without their own icon (see the lookup order above)

| Use for | Name | Code point |
|---|---|---|
| generic cardio | `category-cardio` | `U+E00C` |
| generic dance | `category-dance` | `U+E00D` |
| stretching / mobility | `category-mobility` | `U+E00E` |
| anything else | `category-other` | `U+E00F` |
| generic sport | `category-sport` | `U+E010` |
| generic lift | `category-strength` | `U+E011` |
| generic yoga | `category-yoga` | `U+E012` |
| your own exercise | `custom-exercise` | `U+E013` |

Check legibility at small sizes in [`contact-sheet-16.png`](contact-sheet-16.png) (24 and 16 px).

## Build it yourself

The icons are drawn in code (`build/glyphs.py`) from a shared parts kit
(`build/parts.py`), then outlined and built with fontTools and skia-pathops.
You need Python 3.10 or newer.

```sh
python3 -m venv .venv
.venv/bin/pip install -r build/requirements.lock
./build.sh
```

`./build.sh` draws the stroke sources (`src/`), outlines them (`svg/`), builds
the font, CSS, JSON and pages (`dist/`), and renders the contact sheets. The
build is reproducible: deleting `dist/` and building again gives byte-identical files.
`build/release.sh` collects the release assets, including the zip, into `release/`.

### Add an icon

1. Add a drawing to `build/glyphs.py`:
   ```python
   @glyph("goblet-squat")
   def goblet_squat():
       f, j = figure((12.0, 16.4), front=True,
                     arms=(("to", (11, 10), 1), ("to", (13, 10), -1)),
                     legs=(("to", (9.6, FLOOR), -1), ("to", (14.4, FLOOR), 1)))
       return f + dumbbell((12, 10), angle=90)
   ```
2. Run `build/dev.sh goblet-squat` for a quick build and a zoomed preview in `.zoom.png`.
3. Run `./build.sh`. The new icon gets the next free code point, which is recorded in `codepoints.json`.

Never change or reuse an entry in `codepoints.json`. If an icon is removed,
its entry stays, so the number is never given to a different icon.

### Repository layout

```
build/            drawing kit, glyphs, build scripts, page templates (generate dist/ and demo/ pages), pinned requirements
src/              stroke sources (editable SVG, 24 × 24, 2-unit round strokes)
svg/              outlined glyphs (one filled path each, no strokes, no transforms)
codepoints.json   permanent code points: the source of truth
dist/             the built font, CSS, JSON maps, self-contained explorer.html and sample.html
demo/             usage demo (index.html) and icon explorer, using dist/sayso-exercises.css
data/             exercise catalog used for names, aliases and categories
DESIGN.md         the construction rules
```

## Font details

| | |
|---|---|
| Family | `SaysoExercises` |
| Format | TrueType (`.ttf`), WOFF2 |
| Metrics | 1024 units/em, ascent 960, descent 64, every glyph 1024 wide |
| Grid | 24 × 24 units, 2-unit margin, 2-unit strokes |
| Code points | Private Use Area, from U+E000 |

## Licence

- Font and drawings: [SIL Open Font License 1.1](OFL.txt). You may use, embed
  and redistribute them, including in commercial apps, but not sell the font on its own.
- Build scripts and pages: MIT. See [LICENSE](LICENSE).

Made for [Sayso](https://saysofitness.com), the workout log you talk to.
