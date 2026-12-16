"""Yoga catalog: styles, salutations, poses, breathwork.

Poses rest on a mat; anything touching the mat sits on y = ON (its stroke meets
the mat's top edge). Figures face right; side poses are drawn so the mirror
(`sx-flip`) is the other side.
"""
from math import atan2, degrees

from glyphs import glyph
from parts import (figure, step, mat, box, chevron, ik, FLOOR, THIGH, SHIN, TORSO,
                   UPPER_ARM, FOREARM, NECK, HEAD_R)

ON = FLOOR - 2.0                     # centre line of anything lying on the mat
LEG = THIGH + SHIN
STAND_ON = ON - LEG                  # hip height standing on the mat


def angle(a, b):
    return degrees(atan2(-(b[1] - a[1]), b[0] - a[0]))


# ---- shared pieces --------------------------------------------------------------

def crossed_legs(hip, knee_dx=6.0, knee_dy=2.2, foot_dx=1.8):
    """Front view, seated cross-legged: knees out wide, shins crossing in front."""
    k0, k1 = (hip[0] - knee_dx, hip[1] + knee_dy), (hip[0] + knee_dx, hip[1] + knee_dy)
    fy = hip[1] + knee_dy + 1.8
    return [("line", [hip, k0, (hip[0] + foot_dx, fy)]), ("line", [hip, k1, (hip[0] - foot_dx, fy)])], (k0, k1)


def seated(arms, hip=(12.0, 15.8), **kw):
    """Front view, seated cross-legged, on the mat."""
    f, j = figure(hip, front=True, arms=arms, legs=(), **kw)
    legs, knees = crossed_legs(hip)
    j["knees"] = list(knees)
    return f + legs, j


def hands_on_knees():
    return (("to", (6.8, 16.4), 1), ("to", (17.2, 16.4), -1))


def prayer():
    # forearms meet in front of the chest
    return (("to", (11.4, 12.4), 1), ("to", (12.6, 12.4), -1))


def sun(c, r=2.0):
    """A small sun: a dot with four short rays (stroke 2, so they stay solid)."""
    out = [("dot", c, r)]
    for a in range(0, 360, 45):
        out.append(("line", [step(c, a, r + 1.6), step(c, a, r + 1.9)]))
    return out


def moon(c, r=2.6):
    """A crescent moon: an arc."""
    return [("arc", c, r, 110, 330)]


def breath(c, n=2, gap=2.2, length=3.6, up=0.0):
    """Breath marks: short parallel waves."""
    out = []
    for i in range(n):
        y = c[1] + (i - (n - 1) / 2) * gap
        out.append(("line", [(c[0], y), (c[0] + length * 0.5, y - 0.7 + up), (c[0] + length, y + up)]))
    return out


def prone(hip, torso=0, **kw):
    """Lying face down, head right."""
    return figure(hip, torso=torso, **kw)


# ---- styles -------------------------------------------------------------------------

@glyph("yoga")
def yoga():
    f, j = seated(arms=prayer_at(13.6))
    return mat() + f


@glyph("vinyasa-yoga")
def vinyasa_yoga():
    # high lunge sweeping into the flow: arms forward in line with the back leg
    hip = (11.0, ON - SHIN - 0.6)
    f, j = figure(hip, torso=64, head=36, arms=((70, 70),),
                  legs=((-30, -96), ("to", (3.6, ON), -1)))
    return mat() + f + [("arc", (11.0, 14.0), 9.6, 20, 75)]


@glyph("hatha-yoga")
def hatha_yoga():
    # upward salute: tall, arms raised wide overhead
    f, j = figure((10.6, STAND_ON), front=True, arms=((132, 116), (48, 64)),
                  legs=((-92, -90), (-88, -90)))
    return mat() + f + sun((19.0, 11.4), 1.2)


@glyph("ashtanga-yoga")
def ashtanga_yoga():
    # scale pose (tolasana): cross-legged, lifted off the mat on straight arms
    hip = (12.0, 14.6)
    f, j = figure(hip, front=True, arms=((-120, -92), (-60, -88)), legs=())
    legs, _ = crossed_legs(hip, knee_dx=5.4, knee_dy=1.4)
    return mat() + f + legs


@glyph("yin-yoga")
def yin_yoga():
    # long, quiet floor hold: seated, back rounded, folded over the legs
    hip = (6.6, ON)
    f, j = figure(hip, torso=34, head=-14, arms=((-10, -4),), legs=((0, 0),))
    return mat() + f + moon((18.0, 6.4))


@glyph("restorative-yoga")
def restorative_yoga():
    # supported reclining: lying back over a bolster, knees bent
    hip = (10.0, ON - 1.4)
    f, j = figure(hip, torso=8, head=14, arms=((-150, -170),), legs=((140, -120),))
    return mat() + [("line", [(9.6, ON - 0.8), (15.6, ON - 0.8)])] + f


@glyph("power-yoga")
def power_yoga():
    # chair pose with arms driving up, plus lift marks
    foot = (12.4, ON)
    hip = (9.0, ON - SHIN - 0.4)
    f, j = figure(hip, torso=66, head=36, arms=((88, 88),), legs=(("to", foot, 1),))
    return mat() + f + chevron((18.4, 9.6), 90) + chevron((18.4, 13.0), 90)


@glyph("iyengar-yoga")
def iyengar_yoga():
    # triangle with a block under the lower hand: props
    els = triangle_figure(hand_y=ON - 3.4)
    return mat() + els + [("line", [(15.0, ON - 1.6), (18.4, ON - 1.6)]), ("line", [(15.0, ON), (18.4, ON)]),
                          ("line", [(15.0, ON - 1.6), (15.0, ON)]), ("line", [(18.4, ON - 1.6), (18.4, ON)])]


@glyph("hot-yoga")
def hot_yoga():
    # standing side bend with heat rising
    hip = (9.4, STAND_ON)
    f, j = figure(hip, front=True, torso=88, bend=58, arms=((102, 18), (-62, -78)),
                  legs=((-100, -92), (-80, -88)))
    waves = []
    for x in (16.8, 19.8):
        waves.append(("line", [(x, 17.0), (x + 0.9, 14.6), (x, 12.2), (x + 0.9, 9.8)]))
    return mat() + f + waves


@glyph("kundalini-yoga")
def kundalini_yoga():
    # seated, arms raised in a wide V overhead
    f, j = seated(arms=((140, 120), (40, 60)))
    return mat() + f


@glyph("yoga-nidra")
def yoga_nidra():
    hip = (10.4, ON)
    f, j = figure(hip, torso=0, head=0, arms=((-170, -178),), legs=((180, 180),))
    return mat() + f + moon((17.0, 7.4))


# ---- salutations ----------------------------------------------------------------------

@glyph("sun-salutation-a")
def sun_salutation_a():
    f, j = figure((9.0, STAND_ON), torso=92, head=38, arms=((112, 124),),
                  legs=((-92, -90),))
    return mat() + f + sun((17.6, 6.0))


@glyph("sun-salutation-b")
def sun_salutation_b():
    foot = (11.0, ON)
    hip = (7.6, ON - SHIN - 0.4)
    f, j = figure(hip, torso=66, head=36, arms=((88, 88),), legs=(("to", foot, 1),))
    return mat() + f + sun((17.8, 6.4))


@glyph("moon-salutation")
def moon_salutation():
    hip = (9.4, STAND_ON)
    f, j = figure(hip, front=True, torso=88, bend=58, arms=((102, 18), (-62, -78)),
                  legs=((-100, -92), (-80, -88)))
    return mat() + f + moon((18.0, 7.0))


@glyph("upward-dog")
def upward_dog():
    # legs long on the mat, arms straight, chest high, hips off the floor
    foot = (3.6, ON)
    hand = (15.2, ON)
    hip = (10.0, ON - 1.6)
    f, j = figure(hip, torso=50, head=70, arms=(("to", hand, -1),),
                  legs=((angle(hip, foot), angle(hip, foot)),))
    return mat() + f


@glyph("cobra-pose")
def cobra_pose():
    # hips down, chest lifted on bent arms, elbows tucked
    hip = (9.4, ON)
    f, j = figure(hip, torso=30, head=56, arms=(("to", (14.0, ON), -1),),
                  legs=((180, 180),))
    return mat() + f


@glyph("childs-pose")
def childs_pose():
    # sitting back on the heels, folded forward, arms long on the mat
    knee = (11.6, ON)
    hip = (7.8, ON - 1.6)
    f, j = figure(hip, torso=-8, head=-20, arms=((-10, 0),), legs=(("to", (4.4, ON), -1),))
    return mat() + f


@glyph("cat-cow")
def cat_cow():
    # all fours: hands under the shoulders, knees under the hips, spine rounded up
    hip = (6.0, ON - THIGH)
    f, j = figure(hip, torso=64, bend=4, head=-64, arms=(("to", (10.0, ON), 1),), legs=((-90, 180),))
    return mat() + f


@glyph("camel-pose")
def camel_pose():
    # kneeling, arching back, hands reaching back to the heels
    knee = (12.0, ON)
    hip = step(knee, 90, THIGH)
    f, j = figure(hip, torso=102, bend=128, head=168, arms=(("to", (8.4, ON - 0.6), 1),),
                  legs=((-90, 180),))
    return mat() + f


@glyph("bow-pose")
def bow_pose():
    # on the belly, chest and knees lifted, hands holding the ankles behind
    hip = (10.8, ON - 0.4)
    f, j = figure(hip, torso=24, head=50, arms=((170, 160),), legs=((160, 60),))
    return mat() + f


@glyph("locust-pose")
def locust_pose():
    hip = (10.2, ON)
    f, j = figure(hip, torso=16, head=26, arms=((190, 190),), legs=((166, 166),))
    return mat() + f


# ---- standing ---------------------------------------------------------------------------

@glyph("mountain-pose")
def mountain_pose():
    f, j = figure((12.0, STAND_ON), front=True, arms=((-96, -92), (-84, -88)),
                  legs=((-93, -90), (-87, -90)))
    return mat(6.0, 18.0) + f


@glyph("chair-pose")
def chair_pose():
    foot = (13.6, ON)
    hip = (10.2, ON - SHIN - 0.4)
    f, j = figure(hip, torso=66, head=36, arms=((88, 88),), legs=(("to", foot, 1),))
    return mat() + f


@glyph("warrior-1")
def warrior_1():
    # front knee bent, back leg long, torso upright, arms straight up
    hip = (12.0, ON - SHIN - 0.2)
    f, j = figure(hip, torso=90, head=40, arms=((102, 100),),
                  legs=((-6, -90), ("to", (4.4, ON), -1)))
    return mat() + f


@glyph("warrior-3")
def warrior_3():
    # balanced on one leg, torso and back leg in one level line, arms forward
    hip = (10.0, STAND_ON)
    f, j = figure(hip, torso=4, head=4, arms=((4, 4),), legs=((-90, -90), (184, 184)))
    return mat(6.0, 14.0) + f


@glyph("reverse-warrior")
def reverse_warrior():
    # warrior II legs, torso leaning back, top arm reaching up and over
    hip = (12.0, ON - SHIN)
    f, j = figure(hip, front=True, torso=106, arms=((-110, -100), (96, 120)),
                  legs=((0, -90), ("to", (5.8, ON), 1)))
    return mat() + f


def triangle_figure(hand_y=ON - 1.6):
    hip = (10.0, STAND_ON + 0.6)
    f, j = figure(hip, front=True, torso=8, head=10,
                  arms=((96, 96), ("to", (15.6, hand_y), 1)),
                  legs=(("to", (15.2, ON), 1), ("to", (4.6, ON), -1)))
    return f


@glyph("triangle-pose")
def triangle_pose():
    return mat() + triangle_figure()


@glyph("extended-side-angle")
def extended_side_angle():
    # front knee bent, torso low over the thigh, top arm extending the back-leg line
    hip = (9.6, ON - SHIN)
    f, j = figure(hip, front=True, torso=26, head=26,
                  arms=((150, 150), ("to", (15.0, ON - 0.4), 1)),
                  legs=((0, -90), ("to", (3.4, ON), -1)))
    return mat() + f


@glyph("half-moon-pose")
def half_moon_pose():
    # on one leg and one hand, torso and lifted leg level, top arm up
    hip = (10.4, STAND_ON)
    f, j = figure(hip, front=True, torso=0, head=0, arms=((90, 90), (-90, -90)),
                  legs=((-90, -90), (180, 180)))
    return mat(6.0, 18.0) + f


@glyph("tree-pose")
def tree_pose():
    # one leg, the other foot on the inner thigh, palms together overhead
    hip = (12.0, STAND_ON)
    f, j = figure(hip, front=True, arms=((132, 106), (48, 74)),
                  legs=((-90, -90), (-30, -150)))
    return mat(7.0, 17.0) + f


@glyph("eagle-pose")
def eagle_pose():
    # knees bent, legs wrapped, arms wrapped in front of the face
    hip = (12.0, ON - LEG + 1.0)
    f, j = figure(hip, front=True, arms=(("to", (13.6, 8.0), -1), ("to", (10.4, 8.6), 1)),
                  legs=(("to", (12.4, ON), -1), ((-50, -130))))
    return mat(7.0, 17.0) + f


@glyph("dancer-pose")
def dancer_pose():
    # standing on one leg, leaning forward, front arm reaching, back foot held high
    hip = (10.0, STAND_ON)
    f, j = figure(hip, torso=40, head=44, arms=((36, 36), (160, 120)),
                  legs=((-90, -90), (-160, 100)))
    return mat(6.0, 14.0) + f


@glyph("high-lunge")
def high_lunge():
    # back knee lifted, torso leaning a little forward, arms in line with it
    hip = (11.6, ON - SHIN - 0.4)
    f, j = figure(hip, torso=76, head=74, arms=((76, 76),),
                  legs=((-6, -90), ("to", (3.4, ON), -1)))
    return mat() + f


@glyph("low-lunge")
def low_lunge():
    # back knee down on the mat, front knee bent, arms up
    hip = (11.6, ON - SHIN + 0.4)
    f, j = figure(hip, torso=92, head=88, arms=((96, 98),),
                  legs=((-4, -90), ("to", (5.4, ON), -1)))
    return mat() + f + [("line", [(5.4, ON), (2.6, ON)])]


@glyph("lizard-pose")
def lizard_pose():
    # low lunge with both forearms down inside the front foot
    hip = (9.0, ON - SHIN + 0.6)
    f, j = figure(hip, torso=-2, head=-10, arms=((-90, 0),),
                  legs=((-8, -88), ("to", (2.6, ON), 1)))
    return mat() + f


@glyph("forward-fold")
def forward_fold():
    hip = (11.0, STAND_ON)
    f, j = figure(hip, torso=-58, head=-80, arms=(("to", (14.4, ON), 1),), legs=((-92, -90),))
    return mat(6.0, 16.0) + f


@glyph("wide-legged-forward-fold")
def wide_legged_forward_fold():
    # front view: legs wide and straight, torso folded down, head hanging between the feet
    hip = (12.0, 11.6)
    chest = (12.0, hip[1] + 2.2)
    head = (12.0, hip[1] + 4.8)
    return mat() + [
        ("line", [(5.4, ON), hip, (18.6, ON)]),
        ("line", [hip, chest]), ("dot", head, 1.8),
        ("line", [(9.2, ON), (10.0, chest[1] + 1.4), chest, (14.0, chest[1] + 1.4), (14.8, ON)]),
    ]


@glyph("side-crow")
def side_crow():
    # like crow, but both knees stacked on one arm and the legs out to the side
    hand = (13.0, ON)
    elbow = (hand[0] - 0.2, hand[1] - 3.3)
    shoulder = (hand[0] + 1.0, elbow[1] - 3.2)
    hip = step(shoulder, 168, TORSO)
    f, j = figure(hip, torso=-12, head=-24, arms=(("to", hand, -1),), legs=((-40, 186),))
    return mat() + f


@glyph("headstand")
def headstand():
    # head and forearms down, body and legs straight up
    head_c = (12.0, ON - 1.0 - HEAD_R + 1.0)
    s = (12.0, head_c[1] - NECK)
    hip = (12.0, s[1] - TORSO)
    f, j = figure(hip, torso=-90, head=-90, arms=((-60, 0),), legs=((90, 90),))
    return mat() + f


@glyph("forearm-stand")
def forearm_stand():
    # forearms down, head lifted off the mat, back arching, legs over
    hip = (11.0, 7.8)
    f, j = figure(hip, torso=-74, head=-30, arms=((-80, 0),), legs=((96, 140),))
    return mat() + f


@glyph("handstand-yoga")
def handstand_yoga():
    hand = (12.0, ON)
    s = (12.0, ON - UPPER_ARM - FOREARM)
    hip = (12.0, s[1] - TORSO)
    f, j = figure(hip, front=True, torso=-90, head=-90, arms=((-114, -100), (-66, -80)),
                  legs=((130, 120), (50, 60)))
    return mat(6.0, 18.0) + f


@glyph("shoulder-stand")
def shoulder_stand():
    # on the shoulders, torso and legs straight up, hands on the back
    s = (11.4, ON)
    hip = (11.4, ON - TORSO)
    f, j = figure(hip, torso=-90, head=180, arms=((180, 80),), legs=((90, 90),))
    return mat() + f


@glyph("plow-pose")
def plow_pose():
    # on the shoulders, legs folded over the head to the mat behind
    hip = (11.6, ON - TORSO)
    f, j = figure(hip, torso=-90, head=0, arms=((0, 0),), legs=((150, 236),))
    return mat() + f


@glyph("wheel-pose")
def wheel_pose():
    # full backbend: hands and feet down, belly up in a high arch
    hip = (8.8, 10.4)
    f, j = figure(hip, torso=-8, bend=-50, head=-80, arms=(("to", (16.4, ON), -1),),
                  legs=(("to", (4.0, ON), 1),))
    return mat() + f


@glyph("bridge-pose")
def bridge_pose():
    # shoulders down, hips lifted high, hands clasped under the back
    hip = (12.6, 13.4)
    f, j = figure(hip, torso=216, head=200, arms=((-30, 0),),
                  legs=(("to", (16.6, ON), -1),))
    return mat() + f


@glyph("fish-pose")
def fish_pose():
    # lying back, chest lifted high, crown of the head on the mat
    hip = (8.0, ON)
    f, j = figure(hip, torso=16, bend=30, head=-60, arms=((-160, 180),), legs=((180, 180),))
    return mat() + f


# ---- seated and supine ----------------------------------------------------------------------

def seated_side(torso, arms, legs, head=None, hip=(8.0, ON)):
    return figure(hip, torso=torso, head=head, arms=arms, legs=legs)


@glyph("seated-forward-fold")
def seated_forward_fold():
    f, j = seated_side(18, arms=((6, 0),), legs=((0, 0),), head=10, hip=(6.4, ON))
    return mat() + f


@glyph("head-to-knee")
def head_to_knee():
    # one leg long, the other folded in, chest folding over the long leg
    f, j = seated_side(22, arms=((6, 0),), legs=((0, 0), (60, -150)), head=12, hip=(6.4, ON))
    return mat() + f


@glyph("bound-angle")
def bound_angle():
    # front view: soles together, knees dropped wide, hands at the feet
    hip = (12.0, 15.8)
    f, j = figure(hip, front=True, arms=(("to", (11.0, ON - 0.4), 1), ("to", (13.0, ON - 0.4), -1)),
                  legs=())
    legs = [("line", [hip, (5.6, ON - 0.4), (11.2, ON)]), ("line", [hip, (18.4, ON - 0.4), (12.8, ON)])]
    return mat() + f + legs


@glyph("happy-baby")
def happy_baby():
    # on the back, knees wide toward the armpits, soles up, hands on the feet
    hip = (9.0, ON)
    f, j = figure(hip, torso=0, head=0, arms=((70, 80),), legs=((70, 90),))
    return mat() + f


@glyph("boat-pose")
def boat_pose():
    # balanced on the sit bones in a V: legs and torso up, arms forward
    hip = (10.6, ON - 0.4)
    f, j = figure(hip, torso=120, head=110, arms=((4, 4),), legs=((44, 44),))
    return mat() + f


@glyph("yoga-plank")
def yoga_plank():
    # high plank: straight arms, one line from heels to head
    foot = (3.6, ON)
    s_y = ON - UPPER_ARM - FOREARM
    L = LEG + TORSO
    rise = ON - s_y
    ang = degrees(atan2(rise, (L * L - rise * rise) ** 0.5))
    hip = step(foot, ang, LEG)
    f, j = figure(hip, torso=ang, head=ang, arms=((-90, -90),), legs=((ang + 180, ang + 180),))
    return mat() + f


@glyph("chaturanga")
def chaturanga():
    # low hover: body level just above the mat, elbows bent back at 90°
    foot = (3.2, ON)
    y = ON - 3.0
    hip = (3.2 + 6.6, y + 0.6)
    f, j = figure(hip, torso=0, head=0, arms=((206, -90),), legs=((angle(hip, foot), angle(hip, foot)),))
    return mat() + f


@glyph("side-plank-pose")
def side_plank_pose():
    # straight-arm side plank, top arm up
    foot = (3.8, ON)
    ang = 32
    hip = step(foot, ang, LEG)
    f, j = figure(hip, torso=ang, head=ang, arms=(("to", (step(hip, ang, TORSO)[0] + 1.0, ON), 1), (90, 90)),
                  legs=((ang + 180, ang + 180),))
    return mat() + f


@glyph("seated-twist")
def seated_twist():
    # seated, one knee up, the opposite elbow hooked outside it, other hand behind
    hip = (9.6, ON)
    f, j = figure(hip, torso=90, head=60, arms=(("to", (13.6, 13.2), -1), ("to", (6.0, ON), 1)),
                  legs=((50, -80), (0, 0)))
    return mat() + f


@glyph("supine-twist")
def supine_twist():
    # on the back, arm out to the side, knees dropped over to the other side
    hip = (9.6, ON)
    f, j = figure(hip, torso=0, head=0, arms=((90, 90),), legs=((140, -150),))
    return mat() + f


@glyph("lotus-pose")
def lotus_pose():
    # cross-legged with the feet up on the thighs, hands resting on the knees
    hip = (12.0, 15.8)
    f, j = figure(hip, front=True, arms=hands_on_knees(), legs=())
    legs = [("line", [hip, (6.0, 18.0), (14.6, 16.6)]), ("line", [hip, (18.0, 18.0), (9.4, 16.6)])]
    return mat() + f + legs


@glyph("garland-pose")
def garland_pose():
    # deep squat, heels down, knees wide, palms together at the chest
    hip = (12.0, ON - 2.8)
    f, j = figure(hip, front=True, arms=prayer_at(hip[1] - TORSO + 2.6),
                  legs=(("to", (9.4, ON), -1), ("to", (14.6, ON), 1)))
    return mat() + f


def prayer_at(y):
    return (("to", (11.4, y), 1), ("to", (12.6, y), -1))


@glyph("legs-up-the-wall")
def legs_up_the_wall():
    hip = (14.0, ON)
    f, j = figure(hip, torso=180, head=180, arms=((-170, -180),), legs=((90, 90),))
    return mat(3.0, 17.4) + f + [("line", [(17.4, FLOOR), (17.4, 3.4)])]


@glyph("corpse-pose")
def corpse_pose():
    hip = (10.4, ON)
    f, j = figure(hip, torso=0, head=0, arms=((-170, -178),), legs=((180, 180),))
    return mat() + f


@glyph("splits-yoga")
def splits_yoga():
    # front split flat on the mat, torso tall, arms up
    hip = (12.0, ON - 0.2)
    f, j = figure(hip, torso=90, head=46, arms=((104, 100),), legs=((0, 0), (180, 180)))
    return mat() + f


# ---- breathwork (seated, front view) -------------------------------------------------------

@glyph("pranayama")
def pranayama():
    f, j = seated(arms=hands_on_knees())
    h = j["head"]
    return mat() + f + breath((h[0] + 3.4, h[1] + 0.4), n=2, gap=2.4, length=3.0)


@glyph("kapalbhati")
def kapalbhati():
    # forceful exhales from the belly
    f, j = seated(arms=hands_on_knees())
    return mat() + f + chevron((16.0, 12.0), 0, 1.4) + chevron((18.4, 12.0), 0, 1.4)


@glyph("alternate-nostril-breathing")
def alternate_nostril_breathing():
    # right hand raised to the nose, left hand on the knee
    f, j = seated(arms=(("to", (6.8, 16.4), 1), ("to", (12.6, j_head_y() + 0.4), 1)))
    return mat() + f


def j_head_y():
    return 15.8 - TORSO - NECK


@glyph("bhastrika")
def bhastrika():
    # bellows breath: arms pumping up overhead
    f, j = seated(arms=((150, 96), (30, 84)))
    return mat() + f + chevron((3.4, 8.6), 90, 1.4) + chevron((20.6, 8.6), 90, 1.4)


@glyph("bhramari")
def bhramari():
    # humming bee: elbows out, hands closing the ears
    f, j = seated(arms=(("to", (9.4, j_head_y()), -1), ("to", (14.6, j_head_y()), 1)))
    return mat() + f


@glyph("pigeon-pose")
def pigeon_pose():
    # front knee folded forward, back leg long behind along the mat, chest lifted
    hip = (10.4, ON - 1.6)
    f, j = figure(hip, torso=96, head=100, arms=(("to", (13.4, ON), 1),),
                  legs=((-20, 200), (186, 180)))
    return mat() + f


