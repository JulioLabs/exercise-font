# Sayso Exercises: an icon font of workout pictograms

An open icon font with **one pictogram per exercise**: bench press, squat,
deadlift, crow pose, running, swimming and more. You use it like Font Awesome,
addressing each icon by name, in a web page, a React Native / Expo app, or
anything else that can load a TTF or WOFF2.

![The glyphs at 48 px](contact-sheet.png)

- **One family.** Every exercise icon is built from the same figure (head, torso, limbs)
  and the same equipment parts. The drawing rules are in [DESIGN.md](DESIGN.md).
- **One colour.** Each glyph takes the colour of the surrounding text, so it
  works on dark and light backgrounds.
- **Stable names and code points.** An icon keeps its code point forever
  (Private Use Area, from U+E000).
- **Free to use.** The font is under the SIL Open Font License 1.1 and the code under MIT.

<!-- STATUS:START -->
> **Status: all 276 glyphs drawn.** The whole catalog, the common activities, the habits and the fallbacks. New icons get new code points; existing ones never change.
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

### One category only

If you only need one kind of activity, take the font for that category. It is
much smaller. Each zip holds the `.ttf`, `.woff2`, `.css`, a glyph map and the
licence. The icons keep the **same code points and class names** as in the full
font, so you can switch to the full font later without changing your markup.

| Category | Icons | Download |
|---|---|---|
| Strength | 83 | [`sayso-exercises-strength.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-strength.zip) |
| Yoga | 74 | [`sayso-exercises-yoga.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-yoga.zip) |
| Cardio | 21 | [`sayso-exercises-cardio.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-cardio.zip) |
| Mobility | 5 | [`sayso-exercises-mobility.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-mobility.zip) |
| Sport | 30 | [`sayso-exercises-sport.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-sport.zip) |
| Dance | 15 | [`sayso-exercises-dance.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-dance.zip) |
| Combat | 21 | [`sayso-exercises-combat.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-combat.zip) |
| Habits | 49 | [`sayso-exercises-habits.zip`](https://github.com/JulioLabs/exercise-font/releases/latest/download/sayso-exercises-habits.zip) |

Combat covers martial arts and fight sports: boxing, kickboxing, Muay Thai,
karate, judo, jujitsu, Brazilian jiu-jitsu, taekwondo, MMA, wrestling, aikido,
kung fu, capoeira, Krav Maga, kendo, fencing, sumo and the punching bag. The
sport font still carries the nine combat icons it had in v0.2.0, so upgrading
never takes an icon away.

Habits are things people tick off each day, drawn as objects: water, diet, sleep,
journaling, reading, vitamins and more. Habits to **quit** are named `no-*` and
are struck through: `no-smoking`, `no-alcohol`, `no-sugar`, `no-phone`… The habits
font also has meditation, breathing, stretching, walking, running and yoga.

Each category font includes the common activities of that kind (padel is in sport,
boxing in combat, tango in dance, meditation in yoga), that category's fallback icon
and `custom-exercise`. Its family name is `SaysoExercises<Category>` (for example
`SaysoExercisesYoga`). All of them use the `.sx` class, so load **one** category
stylesheet per page; if you need icons from two categories, use the full font.
They are also in the repo under
[`dist/categories/`](dist/categories/), so the CDN link below works with
`dist/categories/sayso-exercises-yoga.css` too.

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
      href="https://cdn.jsdelivr.net/gh/JulioLabs/exercise-font@v0.4.0/dist/sayso-exercises.css">

<i class="sx sx-bench-press"></i> Bench press
```

Pin the version tag (`@v0.4.0`) so an update never changes your page by surprise.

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

**Yoga** (70 of 70)

| Name | Class / glyph name | Code point |
|---|---|---|
| Yoga | `yoga` | `U+E09E` |
| Vinyasa Yoga | `vinyasa-yoga` | `U+E098` |
| Hatha Yoga | `hatha-yoga` | `U+E078` |
| Ashtanga Yoga | `ashtanga-yoga` | `U+E060` |
| Yin Yoga | `yin-yoga` | `U+E09D` |
| Restorative Yoga | `restorative-yoga` | `U+E08A` |
| Power Yoga | `power-yoga` | `U+E088` |
| Iyengar Yoga | `iyengar-yoga` | `U+E07D` |
| Hot Yoga | `hot-yoga` | `U+E07C` |
| Kundalini Yoga | `kundalini-yoga` | `U+E07F` |
| Yoga Nidra | `yoga-nidra` | `U+E09F` |
| Sun Salutation A | `sun-salutation-a` | `U+E092` |
| Sun Salutation B | `sun-salutation-b` | `U+E093` |
| Moon Salutation | `moon-salutation` | `U+E085` |
| Downward-Facing Dog | `downward-dog` | `U+E005` |
| Upward-Facing Dog | `upward-dog` | `U+E097` |
| Cobra Pose | `cobra-pose` | `U+E06C` |
| Child's Pose | `childs-pose` | `U+E06B` |
| Mountain Pose | `mountain-pose` | `U+E086` |
| Chair Pose | `chair-pose` | `U+E069` |
| Warrior I | `warrior-1` | `U+E099` |
| Warrior II | `warrior-2` | `U+E00B` |
| Warrior III | `warrior-3` | `U+E09A` |
| Reverse Warrior | `reverse-warrior` | `U+E08B` |
| Triangle Pose | `triangle-pose` | `U+E096` |
| Extended Side Angle | `extended-side-angle` | `U+E070` |
| Half Moon Pose | `half-moon-pose` | `U+E075` |
| Tree Pose | `tree-pose` | `U+E095` |
| Eagle Pose | `eagle-pose` | `U+E06F` |
| Dancer Pose | `dancer-pose` | `U+E06E` |
| Crow Pose | `crow-pose` | `U+E002` |
| Side Crow | `side-crow` | `U+E08F` |
| Headstand | `headstand` | `U+E07A` |
| Shoulder Stand | `shoulder-stand` | `U+E08E` |
| Plow Pose | `plow-pose` | `U+E087` |
| Forearm Stand | `forearm-stand` | `U+E072` |
| Handstand (Yoga) | `handstand-yoga` | `U+E076` |
| Wheel Pose | `wheel-pose` | `U+E09B` |
| Bridge Pose | `bridge-pose` | `U+E066` |
| Camel Pose | `camel-pose` | `U+E067` |
| Bow Pose | `bow-pose` | `U+E065` |
| Locust Pose | `locust-pose` | `U+E082` |
| Pigeon Pose | `pigeon-pose` | `U+E0A1` |
| Lizard Pose | `lizard-pose` | `U+E081` |
| Low Lunge | `low-lunge` | `U+E084` |
| High Lunge | `high-lunge` | `U+E07B` |
| Standing Forward Fold | `forward-fold` | `U+E073` |
| Seated Forward Fold | `seated-forward-fold` | `U+E08C` |
| Wide-Legged Forward Fold | `wide-legged-forward-fold` | `U+E09C` |
| Head-to-Knee Pose | `head-to-knee` | `U+E079` |
| Bound Angle Pose | `bound-angle` | `U+E064` |
| Happy Baby | `happy-baby` | `U+E077` |
| Boat Pose | `boat-pose` | `U+E063` |
| Plank Pose | `yoga-plank` | `U+E0A0` |
| Chaturanga | `chaturanga` | `U+E06A` |
| Side Plank Pose | `side-plank-pose` | `U+E090` |
| Cat-Cow | `cat-cow` | `U+E068` |
| Seated Twist | `seated-twist` | `U+E08D` |
| Supine Twist | `supine-twist` | `U+E094` |
| Lotus Pose | `lotus-pose` | `U+E083` |
| Garland Pose | `garland-pose` | `U+E074` |
| Legs Up the Wall | `legs-up-the-wall` | `U+E080` |
| Fish Pose | `fish-pose` | `U+E071` |
| Corpse Pose | `corpse-pose` | `U+E06D` |
| Front Splits | `splits-yoga` | `U+E091` |
| Pranayama | `pranayama` | `U+E089` |
| Kapalbhati | `kapalbhati` | `U+E07E` |
| Alternate Nostril Breathing | `alternate-nostril-breathing` | `U+E05F` |
| Bhastrika | `bhastrika` | `U+E061` |
| Bhramari | `bhramari` | `U+E062` |

**Cardio** (14 of 14)

| Name | Class / glyph name | Code point |
|---|---|---|
| Running | `running` | `U+E009` |
| Treadmill Run | `treadmill` | `U+E0D8` |
| Treadmill Walk | `treadmill-walk` | `U+E0D9` |
| Walking | `walking` | `U+E0DC` |
| Hiking | `hiking` | `U+E0B7` |
| Cycling | `cycling` | `U+E003` |
| Stationary Bike | `stationary-bike` | `U+E0D1` |
| Rowing | `rowing` | `U+E0C7` |
| Swimming | `swimming` | `U+E00A` |
| Elliptical | `elliptical` | `U+E0B1` |
| Stair Climber | `stair-climber` | `U+E0D0` |
| Jump Rope | `jump-rope` | `U+E0BA` |
| HIIT | `hiit` | `U+E0B6` |
| Air Bike | `assault-bike` | `U+E0A2` |

**Mobility** (3 of 3)

| Name | Class / glyph name | Code point |
|---|---|---|
| Stretching | `stretching` | `U+E0D2` |
| Foam Rolling | `foam-rolling` | `U+E0B2` |
| Pilates | `pilates` | `U+E0C6` |

**Sport** (7 of 7)

| Name | Class / glyph name | Code point |
|---|---|---|
| Basketball | `basketball` | `U+E0A7` |
| Football | `football` | `U+E0B3` |
| Tennis | `tennis` | `U+E0D7` |
| Badminton | `badminton` | `U+E0A4` |
| Cricket | `cricket` | `U+E0AF` |
| Climbing | `climbing` | `U+E0AE` |
| Martial Arts | `martial-arts` | `U+E0C0` |

**Dance** (8 of 8)

| Name | Class / glyph name | Code point |
|---|---|---|
| Bachata | `bachata` | `U+E0A3` |
| Salsa | `salsa` | `U+E0C8` |
| Zumba | `zumba` | `U+E0DF` |
| Hip Hop Dance | `hip-hop-dance` | `U+E0B8` |
| Ballet | `ballet` | `U+E0A5` |
| Dance | `dance` | `U+E0B0` |
| Kizomba | `kizomba` | `U+E0BE` |
| Bollywood Dance | `bollywood-dance` | `U+E0AA` |

**Combat** (18 of 18)

| Name | Class / glyph name | Code point |
|---|---|---|
| Boxing | `boxing` | `U+E0AC` |
| Kickboxing | `kickboxing` | `U+E0BD` |
| Muay thai | `muay-thai` | `U+E0C3` |
| Karate | `karate` | `U+E0BB` |
| Judo | `judo` | `U+E0B9` |
| Bjj | `bjj` | `U+E0A9` |
| Taekwondo | `taekwondo` | `U+E0D5` |
| Mma | `mma` | `U+E0C2` |
| Wrestling | `wrestling` | `U+E0DE` |
| Jujitsu | `jujitsu` | `U+E0E4` |
| Aikido | `aikido` | `U+E0E0` |
| Kung fu | `kung-fu` | `U+E0E7` |
| Capoeira | `capoeira` | `U+E0E1` |
| Krav maga | `krav-maga` | `U+E0E6` |
| Kendo | `kendo` | `U+E0E5` |
| Fencing | `fencing` | `U+E0E3` |
| Sumo | `sumo` | `U+E0E9` |
| Punching bag | `punching-bag` | `U+E0E8` |

**Habits** (41 of 41)

| Name | Class / glyph name | Code point |
|---|---|---|
| Drink water | `water` | `U+E111` |
| Healthy diet | `diet` | `U+E0EF` |
| Eat fruit | `fruit` | `U+E0F1` |
| Eat vegetables | `vegetables` | `U+E10D` |
| Cook at home | `cooking` | `U+E0EE` |
| Fasting | `fasting` | `U+E0F0` |
| Sleep | `sleep` | `U+E109` |
| Wake up early | `wake-early` | `U+E10F` |
| Make the bed | `make-bed` | `U+E0F5` |
| Journaling | `journaling` | `U+E0F3` |
| Reading | `reading` | `U+E106` |
| Learning | `learning` | `U+E0F4` |
| Plan the day | `plan-day` | `U+E105` |
| Gratitude | `gratitude` | `U+E0F2` |
| Vitamins | `vitamins` | `U+E10E` |
| Medication | `medication` | `U+E0F6` |
| Brush teeth | `brush-teeth` | `U+E0EA` |
| Skincare | `skincare` | `U+E108` |
| Cold shower | `cold-shower` | `U+E0ED` |
| Get sunlight | `sunlight` | `U+E10B` |
| Weigh in | `weigh-in` | `U+E113` |
| Daily steps | `steps` | `U+E10A` |
| Practise music | `music-practice` | `U+E0F7` |
| Save money | `save-money` | `U+E107` |
| Tidy up | `tidy-up` | `U+E10C` |
| Call family | `call-family` | `U+E0EB` |
| Walk the dog | `walk-dog` | `U+E110` |
| Water the plants | `water-plants` | `U+E112` |
| No smoking | `no-smoking` | `U+E0FF` |
| No vaping | `no-vaping` | `U+E104` |
| No alcohol | `no-alcohol` | `U+E0F8` |
| No caffeine | `no-caffeine` | `U+E0F9` |
| No sugar | `no-sugar` | `U+E102` |
| No soda | `no-soda` | `U+E101` |
| No junk food | `no-junk-food` | `U+E0FC` |
| Less phone time | `no-phone` | `U+E0FD` |
| No social media | `no-social-media` | `U+E100` |
| No TV | `no-tv` | `U+E103` |
| No gaming | `no-gaming` | `U+E0FB` |
| No gambling | `no-gambling` | `U+E0FA` |
| No impulse buying | `no-shopping` | `U+E0FE` |

**Common activities** (24 of 24)

| Name | Class / glyph name | Code point |
|---|---|---|
| Tango | `tango` | `U+E0D6` |
| Waltz | `waltz` | `U+E0DD` |
| Kathak | `kathak` | `U+E0BC` |
| Bhangra | `bhangra` | `U+E0A8` |
| Barre | `barre` | `U+E0A6` |
| Sprint | `sprint` | `U+E0CE` |
| Marathon | `marathon` | `U+E0BF` |
| Trek | `trek` | `U+E0DA` |
| Spin bike | `spin-bike` | `U+E0CD` |
| Tabata | `tabata` | `U+E0D3` |
| Soccer | `soccer` | `U+E0CC` |
| Futsal | `futsal` | `U+E0B4` |
| Table tennis | `table-tennis` | `U+E0D4` |
| Squash | `squash` | `U+E0CF` |
| Padel | `padel` | `U+E0C4` |
| Pickleball | `pickleball` | `U+E0C5` |
| Volleyball | `volleyball` | `U+E0DB` |
| Golf | `golf` | `U+E0B5` |
| Bouldering | `bouldering` | `U+E0AB` |
| Skateboarding | `skateboarding` | `U+E0C9` |
| Skating | `skating` | `U+E0CA` |
| Skiing | `skiing` | `U+E0CB` |
| Meditation | `meditation` | `U+E0C1` |
| Breathing | `breathing` | `U+E0AD` |

**Fallbacks** (10 of 10)

| Name | Class / glyph name | Code point |
|---|---|---|
| Category strength | `category-strength` | `U+E011` |
| Category cardio | `category-cardio` | `U+E00C` |
| Category yoga | `category-yoga` | `U+E012` |
| Category mobility | `category-mobility` | `U+E00E` |
| Category sport | `category-sport` | `U+E010` |
| Category dance | `category-dance` | `U+E00D` |
| Category combat | `category-combat` | `U+E0E2` |
| Category habits | `category-habits` | `U+E0EC` |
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
