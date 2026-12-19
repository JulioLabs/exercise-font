# Sayso Exercises: construction rules

One family of pictograms, one glyph per exercise. Every icon is built from the
parts kit below and nothing else; the rules live in code in `build/parts.py`,
so a new drawing can't drift from them.

![Parts kit](docs/parts.png)

## Grid

- **24 × 24 units**, y pointing down. **Live area 20 × 20** (2-unit margin,
  dashed lime in the diagram and in the explorer's big preview).
- Drawings are centred horizontally on the live area automatically
  (`build/draw.py`); the vertical position is set by the pose (feet on the floor line).
- Exception, allowed only for equipment held overhead (overhead press): a plate
  may reach 1 unit into the margin. Nothing ever leaves the 24 box.

## Stroke

- Everything is a **2-unit stroke, round caps, round joins**, or a filled circle.
- Sources (`src/`) keep the strokes; `build/outline.py` turns them into one
  filled, overlap-free path per glyph (`svg/`), with no strokes and no transforms.
- **One colour**: no second tone, no gradients, no hairlines. The app tints the glyph.
- **Counters stay open at 16 px**: any hole must be at least ~2.4 units across
  (≈1.6 px at 16 px). The side-view barbell plate is *not* drawn as a ring for
  this reason; the kettlebell's handle keeps a 2.8-unit hole.
- Shapes that must read as separate (head and bar, bench and body) keep a gap of at least 0.5 unit, 1 where possible.

## The figure

| part | size |
|---|---|
| head | filled circle, Ø 3.6 |
| neck | head centre is 2.6 from the shoulder point, along the torso (or tilted with `head=`) |
| torso | one line, hip → shoulder, 4.4 |
| arm | upper 3.4 + forearm 3.3 |
| leg | thigh 3.4 + shin 3.4 |
| front-view shoulders | a 3.2 line across the top of the torso; arms hang from its ends |

- No face, hands, feet, gender cues or clothing. Proportions never change; only the pose does.
- **Side view is the default and faces right.** Use the front view when the
  movement is about the arms opening sideways or going overhead (overhead press,
  pull-up, squat, warrior II): the shoulder line lets raised arms clear the head.
- A standing figure's feet sit on the floor line, y = 21 (bottom edge 22).
- Poses are written as joint directions in degrees (0 = right, 90 = up), or
  as "reach this point" (two-bone IK), e.g. `arms=(("to", (9.6, 7.6), -1),)`.
- **Mirroring:** yoga poses with a left/right side are mirrored by the app
  (`sx-flip` on the web, `transform: [{ scaleX: -1 }]` in RN). Draw them so the
  mirror is the other side of the same pose, never a different pose.

## Equipment (always drawn the same way)

| part | how |
|---|---|
| barbell | bar (11.2 long) + two plates (4 tall strokes, 1 in from the ends). Drawn across the picture even in side view: it is the reading everyone knows, and a side-on plate disc reads as a second head. Overhead and back-squat versions may use a longer bar so the plates clear the hands. |
| barbell, end-on | a plate ring (Ø 6.8, hole 2.8). Only when a bar drawn across would cut through the figure in side view: front squat and power clean (bar racked at the front of the shoulders). |
| dumbbell | 3.2 handle + two 3.6 bells, centred on the hand |
| kettlebell | Ø 5.4 bell + a half-ring handle |
| cable | a pulley (filled Ø 3) and a straight line to the handle |
| machine | one upright and one top beam |
| bench | a pad line with two legs to the floor; incline/decline tilt the pad, nothing else changes |
| mat / floor | one line at y = 21, x 3 → 21; used for floor and yoga work |
| fixed bar | one horizontal line (pull-up bar) |
| wheel | a ring (bikes); stroke 2, hole ≥ 4 |
| box / step | top edge and two sides to the floor (box jump, step-up, calf raise) |
| roller | a filled Ø 3 dot: a machine pad seen end-on (leg extension, leg curl) |
| motion mark | a small chevron, used only where the movement itself is the identity and no pose can show it: shrug (up), calf raises (up), hip abduction (out) / adduction (in), close-grip bench (in), Russian twist (down to the side) |

## What to show

- **The moment that identifies the movement**, not the start: bar over the
  chest (bench press), hips back at the bottom (squat), arms overhead (overhead
  press), the balance (crow), hinge with the bar at the shins (deadlift).
- **Close relatives differ by one big change** — bench angle, bar position,
  arm direction — never by a small detail.
- A glyph must be recognisable at 24 px and clean at 16 px: check
  `contact-sheet-16.png` for every batch. If two glyphs of one category look
  alike at 24 px, redraw one of them.

## Habits

- Habits are **objects, not figures**: a glass, a moon, a notebook. Solid shapes
  with corners rounded by 1, or a 2-unit outline; details are cut out.
- A habit to **quit** is named `no-*` and always struck through: one 2-unit slash from
  top left to bottom right, with 1.2 units of clear space on each side (`no()` in
  `build/glyphs_habits.py`). The slash is the only sign of "don't", so never use it
  on a habit to build.
- Keep the details that identify a struck-through object off that diagonal.

## Palette for review

Graphite `#1C1F24` background, chalk `#F2F1EC`, lime `#C8F53D`; activity
colours strength `#E0393E`, cardio `#2F6FE0`, yoga `#1F9D55`, habits `#A77BEA`,
other `#D9D7CF`. Headings: Archivo Condensed Black, capitals. Every glyph is
checked in all of these on graphite and in dark ink on `#F2F1EC` (explorer →
"On graphite and paper").
