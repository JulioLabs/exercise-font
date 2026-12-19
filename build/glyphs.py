"""Glyph drawings. Each function returns a list of elements (see parts.py).

Register a drawing with @glyph("id"). Figures face right.
"""
from math import sin, pi
from parts import (figure, step, barbell, BAR_HALF, PLATE_H, dumbbell, kettlebell, bench,
                   mat, bar, cable, machine, wheel, FLOOR, THIGH, SHIN, TORSO)

GLYPHS = {}


def glyph(*ids, center=True):
    def deco(fn):
        for i in ids:
            GLYPHS[i] = (fn, center)
        return fn
    return deco


def wave(x0, x1, y, amp=0.9, period=5.0, n=48):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append((x, y + amp * sin((x - x0) / period * 2 * pi)))
    return [("line", pts)]


# ---- first batch ----------------------------------------------------------

@glyph("bench-press")
def bench_press():
    # lying on the bench, bar pressed up over the chest
    hip = (13.8, 14.0)
    f, j = figure(hip, torso=180,
                  arms=(("to", (9.6, 7.6), -1),),
                  legs=(("to", (18.2, FLOOR), -1),))
    return bench(3.8, 14.6, 17.0, legs=(5.6, 12.8)) + f + barbell(j["hands"][0])


@glyph("back-squat")
def back_squat():
    # bottom of the squat (front view): thighs level, knees out, bar resting
    # across the shoulders below the head; arms are left out so it stays clean small
    hip = (12.0, FLOOR - SHIN - 0.6)
    s = (12.0, hip[1] - TORSO)
    y = s[1] + 0.5
    f, j = figure(hip, front=True, arms=None,
                  legs=(("to", (9.4, FLOOR), -1), ("to", (14.6, FLOOR), 1)))
    return f + barbell((12.0, y), half=7.4, plate_h=4.4)


@glyph("deadlift")
def deadlift():
    # bar on the floor against the shins, hips hinged, back flat, arms long
    hip = (7.4, 13.0)
    foot = (11.4, FLOOR)
    y = 22.0 - 1.0 - PLATE_H / 2
    s = step(hip, 26, TORSO)
    f, j = figure(hip, torso=26, head=32, arms=(("to", (s[0] + 0.2, y), 1),),
                  legs=(("to", foot, 1),))
    return f + barbell((s[0] + 0.2, y))


@glyph("overhead-press")
def overhead_press():
    # standing tall, bar locked out overhead (front view)
    hip = (12.0, FLOOR - THIGH - SHIN)
    y = 3.8
    f, j = figure(hip, front=True,
                  arms=(("to", (6.8, y), 1), ("to", (17.2, y), -1)),
                  legs=((-98, -92), (-82, -88)))
    return f + barbell((12.0, y), half=7.4, plate_h=3.2)


@glyph("pull-up")
def pull_up():
    # hanging from the bar, pulling: arms in a V, head just under the bar
    y = 3.4
    hip = (12.0, 13.6)
    f, j = figure(hip, front=True, arms=(("to", (6.8, y), 1), ("to", (17.2, y), -1)),
                  legs=((-96, -90), (-84, -90)))
    return bar(3.2, 20.8, y) + f


@glyph("plank")
def plank():
    # forearm plank: one straight line from heels to head, elbows under shoulders
    from math import atan2, degrees
    foot = (4.0, FLOOR - 2.0)
    elbow_y = FLOOR - 2.0
    L = THIGH + SHIN + TORSO
    rise = (elbow_y - 3.3) - foot[1]
    ang = degrees(atan2(-rise, (L * L - rise * rise) ** 0.5))
    hip = step(foot, ang, THIGH + SHIN)
    f, j = figure(hip, torso=ang, arms=((-90, 0),), legs=((ang + 180, ang + 180),))
    return mat() + f


@glyph("running")
def running():
    hip = (11.0, 12.6)
    f, j = figure(hip, torso=78,
                  arms=((-55, 25), (-125, -95)),
                  legs=((-25, -105), (-120, -175)))
    return f


@glyph("cycling")
def cycling():
    # road bike side on, rider leaning to the bars, one leg on the pedal
    r = 3.0
    back, front = (6.0, 17.8), (18.0, 17.8)
    crank = (11.2, 17.8)
    seat = (9.6, 11.4)
    bars = (16.4, 11.0)
    frame = [("line", [back, crank, (16.0, 12.4), front]),
             ("line", [crank, seat])]
    f, j = figure((seat[0], seat[1] - 0.6), torso=36, arms=(("to", bars, -1),),
                  legs=(("to", (crank[0] + 1.0, crank[1] - 0.4), -1),))
    return wheel(back, r) + wheel(front, r) + frame + f


@glyph("swimming")
def swimming():
    hip = (9.0, 13.2)
    f, j = figure(hip, torso=3, head=-8,
                  arms=((75, 20),),
                  legs=((178, 178),))
    return f + wave(3.0, 21.0, 17.4)


@glyph("crow-pose")
def crow_pose():
    # balance on bent arms, knees on the upper arms, feet lifted off the mat
    hand = (14.4, FLOOR - 2.0)
    elbow = (hand[0] - 0.2, hand[1] - 3.3)
    shoulder = (hand[0] + 1.0, elbow[1] - 3.2)
    hip = step(shoulder, 145, TORSO)
    f, j = figure(hip, torso=-35, head=-25,
                  arms=(("to", hand, -1),),
                  legs=((-62, 150),))
    return mat() + f


@glyph("downward-dog")
def downward_dog():
    foot = (5.0, FLOOR - 2.0)
    hip = step(foot, 62, THIGH + SHIN)
    from math import atan2, degrees
    hand_y = FLOOR - 2.0
    L = TORSO + 6.4
    rise = hand_y - hip[1]
    ang = -degrees(atan2(rise, (L * L - rise * rise) ** 0.5))
    f, j = figure(hip, torso=ang, head=-75,
                  arms=((ang, ang),),
                  legs=((242, 242),))
    return mat() + f


@glyph("warrior-2")
def warrior_2():
    hip = (11.0, FLOOR - SHIN)
    f, j = figure(hip, torso=90, front=True,
                  arms=((180, 180), (0, 0)),
                  legs=((0, -90), ("to", (hip[0] - 6.0, FLOOR), 1)))
    return f


# ---- fallbacks -------------------------------------------------------------

@glyph("category-strength")
def category_strength():
    # a heavy barbell: two plates a side
    y = 12.0
    return [("line", [(3.0, y), (21.0, y)]),
            ("line", [(6.0, y - 4.6), (6.0, y + 4.6)]), ("line", [(18.0, y - 4.6), (18.0, y + 4.6)]),
            ("line", [(9.0, y - 3.0), (9.0, y + 3.0)]), ("line", [(15.0, y - 3.0), (15.0, y + 3.0)])]


@glyph("category-cardio")
def category_cardio():
    # a heart with a pulse line through it
    from math import sin, cos, pi
    pts = []
    for i in range(73):
        t = 2 * pi * i / 72
        x = 16 * sin(t) ** 3
        y = 13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)
        pts.append((12 + x * 0.55, 11.6 - y * 0.55))
    pulse = [(3.0, 12.6), (7.6, 12.6), (9.4, 9.0), (11.6, 16.0), (13.6, 10.4), (14.8, 12.6), (21.0, 12.6)]
    return [("line", pts)] + [("line", pulse)]


@glyph("category-yoga")
def category_yoga():
    # seated cross-legged, hands resting on the knees (front view)
    hip = (12.0, 16.2)
    knees = [(6.0, 18.4), (18.0, 18.4)]
    f, j = figure(hip, front=True,
                  arms=(("to", (6.6, 16.6), 1), ("to", (17.4, 16.6), -1)),
                  legs=())
    legs = [("line", [hip, knees[0], (13.8, 20.4)]), ("line", [hip, knees[1], (10.2, 20.4)])]
    return f + legs


@glyph("category-mobility")
def category_mobility():
    # standing side bend, arms reaching up and over (front view)
    hip = (12.0, FLOOR - THIGH - SHIN + 0.6)
    f, j = figure(hip, front=True, torso=88, bend=58,
                  arms=((102, 18), (-62, -78)),
                  legs=((-112, -100), (-68, -80)))
    return f


@glyph("category-sport")
def category_sport():
    # a ball with two seams
    c, r = (12.0, 12.0), 8.6
    return [("ring", c, r), ("arc", (2.6, 12.0), 6.4, -52, 52), ("arc", (21.4, 12.0), 6.4, 128, 232)]


@glyph("category-dance")
def category_dance():
    # one arm up, one out, a leg kicked to the side (front view)
    hip = (11.0, FLOOR - THIGH - SHIN + 0.4)
    f, j = figure(hip, front=True, torso=96,
                  arms=((140, 100), (10, -30)),
                  legs=(("to", (10.0, FLOOR), -1), (-30, -10)))
    return f


@glyph("category-combat")
def category_combat():
    # a boxing glove: the fist, the thumb tucked against it, a laced cuff below
    return [("dot", (13.0, 8.8), 5.4), ("dot", (7.4, 11.6), 2.4),
            ("line", [(8.4, 17.0), (17.0, 17.0)]), ("line", [(8.4, 19.8), (17.0, 19.8)])]


@glyph("category-other")
def category_other():
    # a star jump: arms and legs spread (front view)
    hip = (12.0, 14.4)
    f, j = figure(hip, front=True,
                  arms=((140, 135), (40, 45)),
                  legs=((-115, -112), (-65, -68)))
    return f


@glyph("custom-exercise")
def custom_exercise():
    # a standing figure with a plus: "your own exercise"
    hip = (9.0, FLOOR - THIGH - SHIN)
    f, j = figure(hip, arms=((-62, -30),), legs=((-95, -90), (-85, -90)))
    plus = [("line", [(17.0, 4.6), (17.0, 11.4)]), ("line", [(13.6, 8.0), (20.4, 8.0)])]
    return f + plus


# category files register into GLYPHS on import
import glyphs_strength  # noqa: E402,F401
import glyphs_yoga  # noqa: E402,F401
import glyphs_other  # noqa: E402,F401
import glyphs_habits  # noqa: E402,F401
