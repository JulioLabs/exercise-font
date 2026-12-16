"""Strength catalog: chest, shoulders, back, arms, legs, full body, core.

Imported by glyphs.py; shares its registry. Figures face right.
"""
from glyphs import glyph, wave  # noqa: F401
from parts import (figure, step, barbell, dumbbell, kettlebell, bench, mat, bar, cable,
                   machine, wheel, chevron, box, roller, plate_side,
                   FLOOR, THIGH, SHIN, TORSO, UPPER_ARM, FOREARM, NECK)

STAND = FLOOR - THIGH - SHIN          # hip height when standing straight


# ---- shared poses ------------------------------------------------------------

def supine_on_bench(arms, hip=(13.8, 14.0), pad=17.0, x0=3.8, x1=14.6):
    """Lying face up on a flat bench, head left, feet on the floor."""
    f, j = figure(hip, torso=180, arms=arms, legs=(("to", (hip[0] + 4.4, FLOOR), -1),))
    return bench(x0, x1, pad, legs=(x0 + 1.8, x1 - 1.8)) + f, j


def inclined(arms, angle=148, hip=(12.4, 15.6)):
    """Seated, leaning back on an incline bench (back pad follows the torso)."""
    f, j = figure(hip, torso=angle, arms=arms, legs=((-8, -88),))
    s = j["shoulder"]
    off = 2.0
    p0 = step(hip, angle - 90, off)
    p1 = step(s, angle - 90, off)
    p1 = step(p1, angle, 0.6)
    seat = [("line", [(hip[0] - 1.6, hip[1] + 2.0), (hip[0] + 2.0, hip[1] + 2.0)]),
            ("line", [(hip[0] + 0.2, hip[1] + 2.0), (hip[0] + 0.2, FLOOR)])]
    return [("line", [p0, p1])] + seat + f, j


def declined(arms, hip=(14.6, 12.6)):
    """Lying head-down on a decline bench, knees hooked over the top end."""
    angle = 198
    f, j = figure(hip, torso=angle, arms=arms, legs=((-30, -100),))
    s = j["shoulder"]
    p0 = step(step(hip, angle + 90, 2.0), angle + 180, 1.2)
    p1 = step(step(s, angle + 90, 2.0), angle, 1.0)
    mid = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2)
    return [("line", [p0, p1]), ("line", [mid, (mid[0], FLOOR)])] + f, j


def standing(arms, x=12.0, legs=((-92, -90), (-88, -90)), **kw):
    return figure((x, STAND), arms=arms, legs=legs, **kw)


def front(arms, x=12.0, legs=((-98, -92), (-82, -88)), hip_y=STAND, **kw):
    return figure((x, hip_y), front=True, arms=arms, legs=legs, **kw)


def hinge(torso, arms, hip=(8.0, 13.4), foot=(11.6, FLOOR), knee_bend=1, head=None):
    return figure(hip, torso=torso, head=head, arms=arms, legs=(("to", foot, knee_bend),))


def _arm(root, target, bend):
    from parts import _limb
    e, h = _limb(root, ("to", target, bend), UPPER_ARM, FOREARM)
    return [("line", [root, e, h])], h


def seat_line(x0, x1, y):
    return [("line", [(x0, y), (x1, y)])]


# ---- chest ------------------------------------------------------------------

@glyph("incline-bench-press")
def incline_bench_press():
    # leaning back on the incline, bar pressed straight up above the shoulders
    els, j = inclined(arms=None, angle=140)
    s = j["shoulder"]
    a, h = _arm(s, (s[0] + 3.0, s[1] - 5.6), -1)
    return els + a + barbell(h, half=2.8, plate_h=2.8)


@glyph("decline-bench-press")
def decline_bench_press():
    # head down on the decline, bar pressed straight up above the shoulders
    els, j = declined(arms=None)
    s = j["shoulder"]
    a, h = _arm(s, (s[0] + 2.6, s[1] - 5.8), -1)
    return els + a + barbell(h, half=2.8, plate_h=2.8)


@glyph("dumbbell-bench-press")
def dumbbell_bench_press():
    els, j = supine_on_bench(arms=(("to", (9.6, 7.8), -1),))
    return els + dumbbell(j["hands"][0], half=2.2, bell=2.2)


@glyph("incline-dumbbell-press")
def incline_dumbbell_press():
    els, j = inclined(arms=None)
    s = j["shoulder"]
    a, h = _arm(s, step(s, 148 - 88, 6.2), -1)
    return els + a + dumbbell(h, half=2.0, bell=2.0)


@glyph("dumbbell-fly")
def dumbbell_fly():
    # arms opened wide in a V over the chest, a dumbbell in each hand
    els, j = supine_on_bench(arms=((128, 128), (52, 52)))
    out = els
    for h in j["hands"]:
        out += dumbbell(h, angle=90, half=1.4, bell=1.6)
    return out


@glyph("cable-crossover")
def cable_crossover():
    # leaning in, arm sweeping down and across from a high pulley behind
    f, j = figure((11.0, STAND), torso=80, head=74, arms=((-20, -40),),
                  legs=((-80, -92), (-104, -96)))
    pulley = (3.6, 3.4)
    return f + [("dot", pulley, 1.5), ("line", [pulley, j["hands"][0]])]


@glyph("pec-deck")
def pec_deck():
    # front view, seated: upper arms out level, forearms up against the pads
    hip = (12.0, 15.0)
    f, j = figure(hip, front=True, arms=((180, 90), (0, 90)),
                  legs=((-110, -90), (-70, -90)))
    frame = [("line", [(3.0, FLOOR), (3.0, 3.0), (21.0, 3.0), (21.0, FLOOR)])]
    return f + frame + seat_line(9.4, 14.6, 16.8)


@glyph("chest-press-machine")
def chest_press_machine():
    # seated, back on the pad, pressing the handles forward
    hip = (8.6, 15.0)
    f, j = figure(hip, torso=92, arms=((-8, 2),), legs=((0, -90),))
    h = j["hands"][0]
    back = [("line", [(6.4, 16.2), (6.4, 8.4)])]
    seat = [("line", [(6.4, 17.2), (11.4, 17.2)]), ("line", [(8.6, 17.2), (8.6, FLOOR)])]
    handle = [("line", [(h[0] + 0.4, h[1] - 2.2), (h[0] + 0.4, h[1] + 2.2)]),
              ("line", [(h[0] + 0.4, h[1] + 2.2), (h[0] + 4.0, h[1] + 2.2), (h[0] + 4.0, FLOOR)])]
    return back + seat + f + handle


@glyph("push-up")
def push_up():
    # bottom of the push-up: body straight and low, elbows bent up behind
    foot = (3.6, FLOOR - 2.0)
    ang = 9
    hip = step(foot, ang, THIGH + SHIN)
    s = step(hip, ang, TORSO)
    f, j = figure(hip, torso=ang, arms=(("to", step(s, -127, 2.1), -1),),
                  legs=((ang + 180, ang + 180),))
    return mat() + f


@glyph("dip")
def dip():
    # front view between the bars: elbows bent up and out, shoulders down at the handles
    y = 12.4
    hip = (12.0, 14.2)
    f, j = figure(hip, front=True, arms=(("to", (6.4, y), -1), ("to", (17.6, y), 1)),
                  legs=((-96, -90), (-84, -90)))
    return f + [("line", [(4.8, y), (6.8, y), (6.8, FLOOR)]),
                ("line", [(19.2, y), (17.2, y), (17.2, FLOOR)])]


@glyph("dumbbell-shoulder-press")
def dumbbell_shoulder_press():
    # front view: elbows out, a dumbbell each side above the head
    f, j = front(arms=((170, 92), (10, 88)))
    out = f
    for h in j["hands"]:
        out += dumbbell((h[0], h[1] - 0.4), half=1.5, bell=1.6)
    return out


@glyph("arnold-press")
def arnold_press():
    # one arm pressed overhead, the other at the start, turning out (front view)
    f, j = front(arms=((124, 110), (-40, 90)))
    a, b = j["hands"]
    return f + dumbbell(a, half=1.5, bell=1.5) + dumbbell(b, angle=90, half=1.3, bell=1.4)


@glyph("lateral-raise")
def lateral_raise():
    f, j = front(arms=((185, 185), (-5, -5)))
    out = f
    for h in j["hands"]:
        out += dumbbell(h, angle=90, half=1.4, bell=1.6)
    return out


@glyph("front-raise")
def front_raise():
    f, j = standing(arms=((2, 2), (-90, -90)), x=9.0)
    return f + dumbbell(j["hands"][0], angle=90, half=1.4, bell=1.6)


@glyph("rear-delt-fly")
def rear_delt_fly():
    # bent over, arms swept back and up
    f, j = hinge(28, arms=((160, 170),), hip=(9.0, 13.4), foot=(11.4, FLOOR))
    return f + dumbbell(j["hands"][0], angle=80, half=1.4, bell=1.6)


@glyph("face-pull")
def face_pull():
    # rope pulled to the face, elbows flared high
    f, j = standing(arms=((150, -6),), x=8.6, head=84)
    h = j["hands"][0]
    pulley = (20.6, h[1])
    return f + [("dot", pulley, 1.5), ("line", [h, pulley])]


@glyph("upright-row")
def upright_row():
    # bar pulled up to the chest, elbows high and out
    f, j = front(arms=(("to", (11.0, 11.6), -1), ("to", (13.0, 11.6), 1)))
    return f + barbell((12.0, 11.6), half=7.6, plate_h=3.6)


@glyph("shrug")
def shrug():
    # arms long, bar at the thighs, shoulders lifted to the ears
    f, j = front(arms=((-98, -94), (-82, -86)))
    a, b = j["hands"]
    s = j["shoulder"]
    return f + barbell((12.0, a[1]), half=7.6, plate_h=3.6) + \
        chevron((s[0] - 4.4, s[1] - 2.6), 90, 1.5) + chevron((s[0] + 4.4, s[1] - 2.6), 90, 1.5)


@glyph("sumo-deadlift")
def sumo_deadlift():
    # front view: wide stance, knees out, hands inside the knees, bar on the floor
    y = 22.0 - 1.0 - 2.0
    hip = (12.0, 14.6)
    f, j = figure(hip, front=True, torso=90,
                  arms=(("to", (10.6, y), 1), ("to", (13.4, y), -1)),
                  legs=(("to", (6.2, FLOOR), -1), ("to", (17.8, FLOOR), 1)))
    return f + barbell((12.0, y), half=8.6, plate_h=4.0)


@glyph("romanian-deadlift")
def romanian_deadlift():
    # legs nearly straight, hips pushed back, bar at the knees
    hip = (8.0, 14.6)
    s = step(hip, 18, TORSO)
    f, j = hinge(18, arms=(("to", (s[0] + 0.2, 17.8), 1),), hip=hip, foot=(9.6, FLOOR), head=24)
    return f + barbell((j["hands"][0][0], 17.8))


@glyph("trap-bar-deadlift")
def trap_bar_deadlift():
    # more upright than a deadlift, hands at the sides on the raised handles
    hip = (9.4, 14.6)
    f, j = hinge(52, arms=((-90, -90),), hip=hip, foot=(12.0, FLOOR), head=60)
    h = j["hands"][0]
    y = 22.0 - 1.0 - 2.0
    frame = [("line", [(h[0] - 4.0, y - 1.6), (h[0] - 4.0, y), (h[0] + 4.0, y), (h[0] + 4.0, y - 1.6)])]
    return f + barbell((h[0], y), half=7.4) + [("line", [h, (h[0], y)])]


@glyph("chin-up")
def chin_up():
    # front view: chin pulled over the bar, elbows bent down under it
    y = 9.8
    hip = (12.0, y + 0.4 + TORSO)
    f, j = figure(hip, front=True, arms=(("to", (8.6, y), 1), ("to", (15.4, y), -1)),
                  legs=((-95, -90), (-85, -90)))
    return bar(3.4, 20.6, y) + f


@glyph("lat-pulldown")
def lat_pulldown():
    # front view, seated: wide bar overhead, cable up to the pulley
    y = 5.0
    hip = (12.0, 15.4)
    f, j = figure(hip, front=True, arms=(("to", (5.8, y), 1), ("to", (18.2, y), -1)),
                  legs=((-110, -90), (-70, -90)))
    return f + bar(4.0, 20.0, y) + [("line", [(12.0, y), (12.0, 2.2)]), ("dot", (12.0, 2.4), 1.4)] \
        + seat_line(9.4, 14.6, 17.0)


@glyph("barbell-row")
def barbell_row():
    # bent over, bar pulled to the belly, elbows up behind
    hip = (8.0, 13.6)
    s = step(hip, 26, TORSO)
    target = (s[0] - 1.6, s[1] + 3.0)
    f, j = hinge(26, arms=(("to", target, -1),), hip=hip, foot=(11.6, FLOOR), head=30)
    return f + barbell(j["hands"][0])


@glyph("dumbbell-row")
def dumbbell_row():
    # one knee and one hand on the bench, rowing the dumbbell up to the hip
    y = 15.6
    hip = (7.2, 11.8)
    f, j = figure(hip, torso=6, head=0,
                  arms=(("to", (12.8, y - 1.0), 1), (150, -88)),
                  legs=((-90, 180), ("to", (3.6, FLOOR), 1)))
    return bench(3.4, 14.6, y, legs=(5.0, 13.0)) + f + dumbbell(j["hands"][1], half=1.4, bell=1.6)


@glyph("seated-cable-row")
def seated_cable_row():
    hip = (7.6, 17.6)
    f, j = figure(hip, torso=96, arms=((-150, 10),), legs=((25, -60),))
    h = j["hands"][0]
    foot = j["feet"][0]
    pulley = (20.6, h[1])
    return seat_line(4.4, 9.6, 19.6) + f + [("line", [h, pulley]), ("dot", pulley, 1.5),
                                            ("line", [(foot[0] + 1.4, foot[1] - 2.4), (foot[0] + 1.4, FLOOR)]),
                                            ("line", [pulley, (pulley[0], FLOOR)])]


@glyph("t-bar-row")
def t_bar_row():
    hip = (8.0, 13.4)
    s = step(hip, 30, TORSO)
    target = (s[0] - 0.4, s[1] + 3.6)
    f, j = hinge(30, arms=(("to", target, -1),), hip=hip, foot=(11.6, FLOOR), head=34)
    h = j["hands"][0]
    pivot = (21.0, FLOOR)
    return f + [("line", [h, pivot]), ("line", [(h[0] - 1.8, h[1]), (h[0] + 1.8, h[1])]),
                ("line", [step(h, -30, 2.6), step(step(h, -30, 2.6), 60, 1.6)]),
                ("line", [step(h, -30, 2.6), step(step(h, -30, 2.6), -120, 1.6)])]


@glyph("inverted-row")
def inverted_row():
    # body straight under a low bar, heels on the floor, chest pulled up
    y = 9.6
    foot = (4.2, FLOOR - 2.0)
    ang = 24
    hip = step(foot, ang, THIGH + SHIN)
    s = step(hip, ang, TORSO)
    f, j = figure(hip, torso=ang, arms=(("to", (s[0] + 0.4, y), 1),), legs=((ang + 180, ang + 180),))
    return mat() + f + [("line", [(9.0, y), (20.6, y), (20.6, FLOOR)])]


@glyph("back-extension")
def back_extension():
    # on a 45° bench: hips on the pad, body straight, arms folded on the chest
    foot = (6.0, FLOOR - 1.6)
    ang = 42
    hip = step(foot, ang, THIGH + SHIN)
    f, j = figure(hip, torso=ang, arms=((ang - 160, ang + 20),), legs=((ang + 180, ang + 180),))
    pad = step(hip, ang - 90, 2.2)
    return f + [("line", [step(pad, ang, 1.6), step(pad, ang + 180, 1.6)]),
                ("line", [pad, (pad[0] + 1.6, FLOOR)]),
                ("line", [(foot[0] + 1.0, FLOOR - 0.2), (pad[0] + 1.6, FLOOR - 0.2)])]


@glyph("good-morning")
def good_morning():
    # bar across the upper back, knees soft, chest bowed forward to level
    hip = (7.0, STAND + 0.4)
    f, j = figure(hip, torso=8, head=-40, arms=None, legs=(("to", (8.6, FLOOR), 1),))
    s = j["shoulder"]
    c = (s[0] - 1.6, s[1] - 2.6)
    a, _ = _arm(s, (c[0] - 0.6, c[1]), 1)
    return f + a + barbell(c, half=3.4, plate_h=3.0)


@glyph("barbell-curl")
def barbell_curl():
    # front view: elbows pinned at the sides, bar curled to the chest
    f, j = front(arms=((-100, 80), (-80, 100)))
    a, b = j["hands"]
    return f + barbell((12.0, a[1]), half=7.0, plate_h=3.6)


@glyph("dumbbell-curl")
def dumbbell_curl():
    # side view: elbow at the side, forearm curled up, dumbbell held level (palm up)
    f, j = standing(arms=((-94, 52),), x=10.0)
    return f + dumbbell(j["hands"][0], angle=0, half=1.9, bell=1.9)


@glyph("hammer-curl")
def hammer_curl():
    # one arm, neutral grip: the dumbbell stands upright in the curled hand
    f, j = standing(arms=((-92, 58),), x=10.0)
    return f + dumbbell(j["hands"][0], angle=90, half=1.9, bell=1.9)


@glyph("preacher-curl")
def preacher_curl():
    # upper arm on the angled pad, forearm curled up with the bar
    hip = (7.4, 15.0)
    f, j = figure(hip, torso=78, arms=((-40, 70),), legs=((0, -90),))
    e = j["elbows"][0]
    s = j["shoulder"]
    pad0 = step(s, -40, 1.0)
    pad0 = (pad0[0] + 0.4, pad0[1] + 2.0)
    pad1 = (e[0] + 0.6, e[1] + 2.0)
    return f + barbell(j["hands"][0], half=4.6, plate_h=3.6) + \
        [("line", [pad0, pad1]), ("line", [pad1, (pad1[0], FLOOR)])] + seat_line(5.2, 9.6, 17.0)


@glyph("cable-curl")
def cable_curl():
    # curling a handle up from a low pulley in front
    f, j = standing(arms=((-92, 40),), x=9.0)
    h = j["hands"][0]
    pulley = (19.6, 19.4)
    return f + [("line", [h, pulley]), ("dot", pulley, 1.5),
                ("line", [step(h, 120, 1.4), step(h, -60, 1.4)])]


@glyph("tricep-pushdown")
def tricep_pushdown():
    # elbows pinned at the sides, pushing the handle down from a high pulley
    f, j = standing(arms=((-84, -56),), x=9.0)
    h = j["hands"][0]
    pulley = (18.0, 3.4)
    return f + [("line", [h, pulley]), ("dot", pulley, 1.5),
                ("line", [step(h, 34, 1.4), step(h, 214, 1.4)])]


@glyph("skull-crusher")
def skull_crusher():
    # lying on the bench: upper arms vertical, forearms folded back, bar above the forehead
    els, j = supine_on_bench(arms=((95, 165),))
    return els + barbell(j["hands"][0], half=4.8, plate_h=3.6)


@glyph("overhead-tricep-extension")
def overhead_tricep_extension():
    # elbow pointing up beside the head, dumbbell lowered behind it
    f, j = standing(arms=((96, -120),), x=11.0, head=60)
    return f + dumbbell(j["hands"][0], angle=90, half=1.5, bell=1.6)


@glyph("close-grip-bench-press")
def close_grip_bench_press():
    els, j = supine_on_bench(arms=(("to", (9.6, 7.6), -1),))
    h = j["hands"][0]
    return els + barbell(h) + chevron((h[0] - 2.4, h[1] - 2.6), 0, 1.4) + chevron((h[0] + 2.4, h[1] - 2.6), 180, 1.4)


@glyph("wrist-curl")
def wrist_curl():
    # seated, forearm resting on the thigh, wrist curling the dumbbell up
    hip = (7.4, 14.6)
    f, j = figure(hip, torso=70, arms=((-62, -4),), legs=((-4, -90),))
    h = j["hands"][0]
    return f + dumbbell((h[0] + 0.8, h[1] - 0.8), angle=90, half=1.4, bell=1.6) + \
        bench(4.0, 10.0, 16.6, legs=(5.4, 8.6))


# ---- legs ------------------------------------------------------------------------

def _squat_side(torso, arms, head=None):
    foot = (13.0, FLOOR)
    knee = step(foot, 64, SHIN)
    hip = (knee[0] - THIGH, knee[1] + 0.2)
    return figure(hip, torso=torso, head=head, arms=arms, legs=(("to", foot, 1),))


@glyph("front-squat")
def front_squat():
    # side view, deep: torso upright, elbows high, the bar racked in front of the shoulders
    f, j = _squat_side(88, arms=None, head=96)
    s = j["shoulder"]
    a, _ = _arm(s, (s[0] + 2.0, s[1] + 0.2), 1)
    return f + a + barbell((s[0] + 4.4, s[1] + 0.2), half=2.8, plate_h=3.0)


@glyph("goblet-squat")
def goblet_squat():
    # front view, deep: knees wide, one dumbbell held upright at the chest by both hands
    hip = (12.0, FLOOR - SHIN - 0.6)
    s = (12.0, hip[1] - TORSO)
    c = (12.0, s[1] + 2.0)
    f, j = figure(hip, front=True, arms=(("to", (c[0] - 1.6, c[1]), 1), ("to", (c[0] + 1.6, c[1]), -1)),
                  legs=(("to", (8.4, FLOOR), -1), ("to", (15.6, FLOOR), 1)))
    return f + dumbbell(c, angle=90, half=1.9, bell=2.0)


@glyph("bodyweight-squat")
def bodyweight_squat():
    f, j = _squat_side(62, arms=((8, 8),), head=72)
    return f


@glyph("hack-squat")
def hack_squat():
    # back flat against the sled, which runs on a steep rail, feet forward on the plate
    angle = 116
    hip = (9.4, 15.0)
    foot = (15.0, FLOOR - 1.2)
    f, j = figure(hip, torso=angle, head=angle - 10, arms=((-40, 40),), legs=(("to", foot, 1),))
    s = j["shoulder"]
    back0 = step(hip, angle + 90, 2.0)
    rail = [("line", [step(back0, angle + 180, 3.4), step(step(s, angle + 90, 2.0), angle, 3.0)])]
    plate = [("line", [(foot[0] - 1.6, foot[1] + 1.4), (foot[0] + 1.4, foot[1] - 1.4)])]
    return rail + f + plate


@glyph("leg-press")
def leg_press():
    # reclined in the seat, feet pushing the plate up and away
    hip = (8.4, 16.6)
    f, j = figure(hip, torso=150, head=140, arms=((-60, 0),), legs=((40, -20),))
    s = j["shoulder"]
    back = step(hip, 150 - 90, -2.0)
    foot = j["feet"][0]
    plate = [("line", [step(foot, 120, 2.6), step(foot, -60, 2.6)])]
    sled = [("line", [step(foot, -60, 2.4), (21.0, FLOOR)])]
    seat = [("line", [(hip[0] - 0.4, hip[1] + 2.0), (hip[0] + 2.0, hip[1] + 2.0), (hip[0] + 2.0, FLOOR)])]
    return [("line", [step(hip, 240, 2.0), step(s, 240, 2.0)])] + seat + f + plate + sled


@glyph("bulgarian-split-squat")
def bulgarian_split_squat():
    # rear foot up on the bench, front knee bent deep
    y = 15.6
    front_foot = (15.0, FLOOR)
    hip = (11.6, 15.4)
    f, j = figure(hip, torso=88, arms=((-92, -90),),
                  legs=(("to", front_foot, 1), ("to", (5.6, y - 1.6), -1)))
    return bench(3.0, 7.6, y, legs=(4.4, 6.4)) + f + dumbbell(j["hands"][0], half=1.4, bell=1.6)


@glyph("lunge")
def lunge():
    # long step forward, front knee at 90°, back knee near the floor
    hip = (11.0, FLOOR - SHIN - 0.4)
    f, j = figure(hip, torso=90, arms=((-92, -90),),
                  legs=((-10, -90), ("to", (5.4, FLOOR), -1)))
    return f + dumbbell(j["hands"][0], half=1.4, bell=1.6)


@glyph("step-up")
def step_up():
    # front foot up on the box, back leg trailing, dumbbells at the sides
    top = 15.4
    hip = (12.4, 11.0)
    f, j = figure(hip, torso=88, arms=((-92, -90),),
                  legs=(("to", (15.6, top - 1.0), 1), ("to", (10.0, FLOOR), -1)))
    return box(13.4, 20.4, top) + f + dumbbell(j["hands"][0], half=1.4, bell=1.6)


@glyph("leg-extension")
def leg_extension():
    hip = (8.6, 14.2)
    f, j = figure(hip, torso=96, arms=((-80, -60),), legs=((0, 8),))
    foot = j["feet"][0]
    return f + roller((foot[0] - 0.4, foot[1] + 2.0)) + \
        [("line", [(6.4, 16.0), (11.8, 16.0)]), ("line", [(6.4, 16.0), (6.4, 8.0)]),
         ("line", [(9.0, 16.0), (9.0, FLOOR)]), ("line", [(12.4, 17.6), (12.4, FLOOR)])]


@glyph("leg-curl")
def leg_curl():
    # face down on the bench, heels pulled up to the glutes
    y = 15.8
    hip = (10.0, y - 2.0)
    f, j = figure(hip, torso=0, head=-6, arms=((-90, 0),), legs=((180, 80),))
    foot = j["feet"][0]
    return bench(3.0, 18.4, y, legs=(5.0, 16.4)) + f + roller((foot[0] - 1.6, foot[1] + 0.4))


@glyph("hip-thrust")
def hip_thrust():
    # shoulders on the bench, hips driven up level, weight across the hips
    y = 16.6
    hip = (12.6, 14.2)
    f, j = figure(hip, torso=188, head=196, arms=((-70, -90),), legs=(("to", (16.6, FLOOR), -1),))
    return bench(2.6, 7.6, y, legs=(4.0, 6.2)) + f + barbell((hip[0], hip[1] - 3.4), half=3.6, plate_h=3.2)


@glyph("glute-bridge")
def glute_bridge():
    # shoulders on the mat, hips lifted high, knees bent
    hip = (12.4, 14.2)
    f, j = figure(hip, torso=212, head=200, arms=((-150, -180),),
                  legs=(("to", (16.4, FLOOR - 2.0), -1),))
    return mat() + f


def _seated_front(arms, legs):
    hip = (12.0, 14.6)
    return figure(hip, front=True, arms=arms, legs=legs)


@glyph("hip-abduction")
def hip_abduction():
    f, j = _seated_front(arms=((-100, -90), (-80, -90)),
                         legs=(("to", (7.6, FLOOR), -1), ("to", (16.4, FLOOR), 1)))
    k0, k1 = j["knees"]
    return f + seat_line(9.6, 14.4, 16.4) + chevron((k0[0] - 2.6, k0[1]), 180, 1.4) + \
        chevron((k1[0] + 2.6, k1[1]), 0, 1.4)


@glyph("hip-adduction")
def hip_adduction():
    # knees squeezed together against the pads
    f, j = _seated_front(arms=((-100, -90), (-80, -90)),
                         legs=(("to", (10.4, FLOOR), -1), ("to", (13.6, FLOOR), 1)))
    k0, k1 = j["knees"]
    return f + seat_line(9.6, 14.4, 16.4) + chevron((k0[0] - 3.4, k0[1] + 1.0), 0, 1.5) + \
        chevron((k1[0] + 3.4, k1[1] + 1.0), 180, 1.5)


@glyph("standing-calf-raise")
def standing_calf_raise():
    # up on the toes on the edge of a step
    top = 18.2
    hip = (10.4, top - 1.6 - THIGH - SHIN)
    f, j = figure(hip, arms=((-92, -90),), legs=((-90, -90),))
    return f + box(8.4, 13.4, top) + chevron((15.8, 9.4), 90) + chevron((15.8, 12.6), 90)


@glyph("seated-calf-raise")
def seated_calf_raise():
    hip = (8.0, 13.6)
    f, j = figure(hip, torso=90, arms=((-60, 0),), legs=((0, -90),))
    k = j["knees"][0]
    return f + [("line", [(k[0] - 2.0, k[1] - 2.0), (k[0] + 2.0, k[1] - 2.0)]),
                ("line", [(k[0] + 2.0, k[1] - 2.0), (k[0] + 2.0, FLOOR)])] + \
        seat_line(6.0, 10.6, 15.6) + [("line", [(8.0, 15.6), (8.0, FLOOR)])] + \
        chevron((k[0] + 4.6, 16.4), 90)


# ---- full body -----------------------------------------------------------------

@glyph("kettlebell-swing")
def kettlebell_swing():
    # top of the swing: hips through, arms straight out at chest height
    f, j = standing(arms=((-4, -4),), x=8.4, torso=96)
    h = j["hands"][0]
    return f + [("arc", (h[0] + 2.0, h[1]), 2.0, 90, 270), ("dot", (h[0] + 4.4, h[1]), 2.7)]


@glyph("turkish-get-up")
def turkish_get_up():
    # sitting up on one hand, the kettlebell held straight up
    hip = (9.4, FLOOR - 2.0)
    f, j = figure(hip, torso=118, head=124, arms=((62, 70), (-150, -120)),
                  legs=((60, -60), (0, -6)))
    return mat() + f + kettlebell(j["hands"][0], up=True)


@glyph("clean")
def clean():
    # the second pull: up on the toes, hips through, bar rising at the hips
    hip = (10.0, STAND - 0.8)
    f, j = figure(hip, torso=96, head=92, arms=((-80, -80),),
                  legs=((-96, -90),))
    h = j["hands"][0]
    return f + barbell(h, half=4.6, plate_h=3.6) + chevron((17.6, 9.6), 90, 2.0) + chevron((17.6, 6.2), 90, 2.0)


@glyph("clean-and-jerk")
def clean_and_jerk():
    # split jerk: legs split front and back, bar locked out overhead
    hip = (11.6, 14.8)
    f, j = figure(hip, torso=90, head=50, arms=(("to", (11.0, 4.0), 1),),
                  legs=(("to", (15.6, FLOOR), 1), ("to", (6.2, FLOOR), -1)))
    return f + barbell((11.0, 4.0), half=6.0, plate_h=3.2)


@glyph("snatch")
def snatch():
    # overhead squat: deep, bar overhead on wide straight arms
    hip = (12.0, FLOOR - SHIN - 0.4)
    s = (12.0, hip[1] - TORSO)
    y = 4.6
    f, j = figure(hip, front=True, arms=(("to", (4.8, y), 1), ("to", (19.2, y), -1)),
                  legs=(("to", (9.4, FLOOR), -1), ("to", (14.6, FLOOR), 1)))
    return f + barbell((12.0, y), half=9.0, plate_h=3.2)


@glyph("thruster")
def thruster():
    # half squat driving up, bar passing the forehead on its way overhead
    hip = (12.0, FLOOR - SHIN - 1.6)
    y = 6.2
    f, j = figure(hip, front=True, arms=(("to", (8.2, y), -1), ("to", (15.8, y), 1)),
                  legs=(("to", (9.0, FLOOR), -1), ("to", (15.0, FLOOR), 1)))
    return f + barbell((12.0, y), half=7.6, plate_h=3.2)


@glyph("farmers-walk")
def farmers_walk():
    f, j = figure((11.0, STAND + 0.3), torso=90, arms=((-90, -90),),
                  legs=((-70, -95), (-112, -112)))
    h = j["hands"][0]
    return f + dumbbell((h[0], h[1] + 0.4), half=2.0, bell=2.2)


@glyph("burpee")
def burpee():
    # the jump at the end: arms thrown up, feet off the floor
    f, j = figure((12.0, STAND - 2.0), front=True, arms=((124, 104), (56, 76)),
                  legs=((-94, -90), (-86, -90)))
    return f + mat(5.0, 19.0)


@glyph("box-jump")
def box_jump():
    top = 13.6
    foot = (13.6, top - 1.0)
    knee = step(foot, 64, SHIN)
    hip = (knee[0] - THIGH, knee[1] + 0.2)
    f, j = figure(hip, torso=60, head=72, arms=((10, 10),), legs=(("to", foot, 1),))
    return box(8.4, 19.6, top) + f


@glyph("muscle-up")
def muscle_up():
    # top: body above the bar, arms straight down onto it
    y = 15.4
    hip = (12.0, 13.6)
    f, j = figure(hip, front=True, arms=(("to", (8.2, y), 1), ("to", (15.8, y), -1)),
                  legs=((-94, -90), (-86, -90)))
    return f + bar(3.0, 21.0, y)


# ---- core --------------------------------------------------------------------------

@glyph("side-plank")
def side_plank():
    # front view on one forearm, body a straight diagonal, top arm up
    foot = (4.0, FLOOR - 2.0)
    ang = 22
    hip = step(foot, ang, THIGH + SHIN)
    f, j = figure(hip, torso=ang, arms=((-90, 0), (90, 90)), legs=((ang + 180, ang + 180),))
    return mat() + f


@glyph("crunch")
def crunch():
    hip = (11.0, FLOOR - 2.0)
    f, j = figure(hip, torso=32, head=40, arms=((70, 200),), legs=((130, -110),))
    return mat() + f


@glyph("sit-up")
def sit_up():
    hip = (10.0, FLOOR - 2.0)
    f, j = figure(hip, torso=74, head=64, arms=((10, 10),), legs=((40, -40),))
    return mat() + f


@glyph("hanging-leg-raise")
def hanging_leg_raise():
    y = 3.6
    hip = (10.4, 13.6)
    f, j = figure(hip, torso=90, head=54, arms=(("to", (10.0, y), 1),), legs=((0, 0),))
    return bar(5.0, 15.0, y) + f


@glyph("russian-twist")
def russian_twist():
    # leaning back in a V, feet up, hands swung down to one side
    hip = (11.0, FLOOR - 2.0)
    f, j = figure(hip, torso=118, head=105, arms=((-40, -70),), legs=((40, -20),))
    return mat() + f + chevron((15.6, 18.0), -90, 1.4)


@glyph("ab-wheel-rollout")
def ab_wheel_rollout():
    # kneeling, body stretched long, arms reaching the wheel far out in front
    knee = (5.2, FLOOR - 2.0)
    hip = step(knee, 72, THIGH)
    f, j = figure(hip, torso=-16, head=10, arms=(("to", (17.8, FLOOR - 3.2), 1),),
                  legs=((252, 180),))
    return mat() + f + [("ring", (18.6, FLOOR - 3.0), 1.5)]


@glyph("cable-crunch")
def cable_crunch():
    # kneeling under a high pulley, rope held at the head, spine curling down
    knee = (6.6, FLOOR - 2.0)
    hip = step(knee, 90, THIGH)
    f, j = figure(hip, torso=40, bend=-10, head=-60, arms=(("to", (12.6, 14.2), 1),), legs=((-90, 180),))
    h = j["hands"][0]
    pulley = (15.0, 3.0)
    return mat() + f + [("line", [h, pulley]), ("dot", pulley, 1.5)]


@glyph("mountain-climber")
def mountain_climber():
    hand = (16.4, FLOOR - 2.0)
    foot = (3.8, FLOOR - 2.0)
    ang = 26
    hip = step(foot, ang, THIGH + SHIN)
    f, j = figure(hip, torso=ang - 6, head=ang - 12, arms=(("to", hand, 1),),
                  legs=((ang + 180, ang + 180), (-40, -150)))
    return mat() + f


@glyph("dead-bug")
def dead_bug():
    # on the back: arms up, one leg out long, the other knee up at 90°
    hip = (9.4, FLOOR - 2.0)
    f, j = figure(hip, torso=0, head=4, arms=((96, 96),), legs=((150, 180), (165, 170)))
    return mat() + f
