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

<!-- STATUS:START -->
> **Status: 95 of 224 glyphs drawn.** The rest of the catalog (yoga, cardio, mobility, sport, dance) and the common activities (padel, boxing, tango…) are on the way. New icons get new code points; existing ones never change.
<!-- STATUS:END -->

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

<!-- ICONS:START -->
**Strength** (81 of 81)

| Name | Class / glyph name | Code point |
|---|---|---|
| Bench Press | `bench-press` | `U+E001` |
| Incline Bench Press | `incline-bench-press` | `U+E03B` |
| Decline Bench Press | `decline-bench-press` | `U+E027` |
| Dumbbell Bench Press | `dumbbell-bench-press` | `U+E029` |
| Incline Dumbbell Press | `incline-dumbbell-press` | `U+E03C` |
| Dumbbell Fly | `dumbbell-fly` | `U+E02B` |
| Cable Crossover | `cable-crossover` | `U+E01D` |
| Pec Deck | `pec-deck` | `U+E048` |
| Machine Chest Press | `chest-press-machine` | `U+E020` |
| Push-Up | `push-up` | `U+E04A` |
| Dip | `dip` | `U+E028` |
| Overhead Press | `overhead-press` | `U+E006` |
| Dumbbell Shoulder Press | `dumbbell-shoulder-press` | `U+E02D` |
| Arnold Press | `arnold-press` | `U+E015` |
| Lateral Raise | `lateral-raise` | `U+E040` |
| Front Raise | `front-raise` | `U+E030` |
| Rear Delt Fly | `rear-delt-fly` | `U+E04B` |
| Face Pull | `face-pull` | `U+E02E` |
| Upright Row | `upright-row` | `U+E05D` |
| Shrug | `shrug` | `U+E050` |
| Deadlift | `deadlift` | `U+E004` |
| Sumo Deadlift | `sumo-deadlift` | `U+E057` |
| Romanian Deadlift | `romanian-deadlift` | `U+E04C` |
| Trap Bar Deadlift | `trap-bar-deadlift` | `U+E05A` |
| Pull-Up | `pull-up` | `U+E008` |
| Chin-Up | `chin-up` | `U+E021` |
| Lat Pulldown | `lat-pulldown` | `U+E03F` |
| Barbell Row | `barbell-row` | `U+E018` |
| Dumbbell Row | `dumbbell-row` | `U+E02C` |
| Seated Cable Row | `seated-cable-row` | `U+E04E` |
| T-Bar Row | `t-bar-row` | `U+E058` |
| Inverted Row | `inverted-row` | `U+E03D` |
| Back Extension | `back-extension` | `U+E016` |
| Good Morning | `good-morning` | `U+E034` |
| Barbell Curl | `barbell-curl` | `U+E017` |
| Dumbbell Curl | `dumbbell-curl` | `U+E02A` |
| Hammer Curl | `hammer-curl` | `U+E036` |
| Preacher Curl | `preacher-curl` | `U+E049` |
| Cable Curl | `cable-curl` | `U+E01F` |
| Tricep Pushdown | `tricep-pushdown` | `U+E05B` |
| Skull Crusher | `skull-crusher` | `U+E053` |
| Overhead Tricep Extension | `overhead-tricep-extension` | `U+E047` |
| Close-Grip Bench Press | `close-grip-bench-press` | `U+E024` |
| Wrist Curl | `wrist-curl` | `U+E05E` |
| Back Squat | `back-squat` | `U+E000` |
| Front Squat | `front-squat` | `U+E031` |
| Goblet Squat | `goblet-squat` | `U+E033` |
| Bodyweight Squat | `bodyweight-squat` | `U+E019` |
| Hack Squat | `hack-squat` | `U+E035` |
| Leg Press | `leg-press` | `U+E043` |
| Bulgarian Split Squat | `bulgarian-split-squat` | `U+E01B` |
| Lunge | `lunge` | `U+E044` |
| Step-Up | `step-up` | `U+E056` |
| Leg Extension | `leg-extension` | `U+E042` |
| Leg Curl | `leg-curl` | `U+E041` |
| Hip Thrust | `hip-thrust` | `U+E03A` |
| Glute Bridge | `glute-bridge` | `U+E032` |
| Hip Abduction | `hip-abduction` | `U+E038` |
| Hip Adduction | `hip-adduction` | `U+E039` |
| Standing Calf Raise | `standing-calf-raise` | `U+E055` |
| Seated Calf Raise | `seated-calf-raise` | `U+E04F` |
| Kettlebell Swing | `kettlebell-swing` | `U+E03E` |
| Turkish Get-Up | `turkish-get-up` | `U+E05C` |
| Power Clean | `clean` | `U+E022` |
| Clean and Jerk | `clean-and-jerk` | `U+E023` |
| Snatch | `snatch` | `U+E054` |
| Thruster | `thruster` | `U+E059` |
| Farmer's Walk | `farmers-walk` | `U+E02F` |
| Burpee | `burpee` | `U+E01C` |
| Box Jump | `box-jump` | `U+E01A` |
| Muscle-Up | `muscle-up` | `U+E046` |
| Plank | `plank` | `U+E007` |
| Side Plank | `side-plank` | `U+E051` |
| Crunch | `crunch` | `U+E025` |
| Sit-Up | `sit-up` | `U+E052` |
| Hanging Leg Raise | `hanging-leg-raise` | `U+E037` |
| Russian Twist | `russian-twist` | `U+E04D` |
| Ab Wheel Rollout | `ab-wheel-rollout` | `U+E014` |
| Cable Crunch | `cable-crunch` | `U+E01E` |
| Mountain Climber | `mountain-climber` | `U+E045` |
| Dead Bug | `dead-bug` | `U+E026` |

**Yoga** (3 of 70)

| Name | Class / glyph name | Code point |
|---|---|---|
| Downward-Facing Dog | `downward-dog` | `U+E005` |
| Warrior II | `warrior-2` | `U+E00B` |
| Crow Pose | `crow-pose` | `U+E002` |

**Cardio** (3 of 14)

| Name | Class / glyph name | Code point |
|---|---|---|
| Running | `running` | `U+E009` |
| Cycling | `cycling` | `U+E003` |
| Swimming | `swimming` | `U+E00A` |

**Fallbacks** (8 of 8)

| Name | Class / glyph name | Code point |
|---|---|---|
| Category strength | `category-strength` | `U+E011` |
| Category cardio | `category-cardio` | `U+E00C` |
| Category yoga | `category-yoga` | `U+E012` |
| Category mobility | `category-mobility` | `U+E00E` |
| Category sport | `category-sport` | `U+E010` |
| Category dance | `category-dance` | `U+E00D` |
| Category other | `category-other` | `U+E00F` |
| Custom exercise | `custom-exercise` | `U+E013` |
<!-- ICONS:END -->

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
