"""Cardio, mobility, sport, dance, and the common activities.

Figures face right. Partner dances use `mirror` so the second dancer faces the first.
"""
from glyphs import glyph
from parts import (figure, step, mat, box, chevron, wheel, bar, FLOOR, THIGH, SHIN,
                   TORSO, UPPER_ARM, FOREARM, NECK, HEAD_R)

ON = FLOOR - 2.0
LEG = THIGH + SHIN
STAND = FLOOR - LEG


# ---- parts used only here -----------------------------------------------------------

def ball(c, r=2.0):
    return [("dot", c, r)]


def racket(hand, angle, length=3.0, r=2.2):
    """A string racket: handle from the hand, an open head (ring) at the end."""
    head = step(hand, angle, length + r)
    return [("line", [hand, step(hand, angle, length)]), ("ring", head, r)]


def paddle(hand, angle, length=1.6, r=2.4):
    """A solid paddle (table tennis, padel, pickleball)."""
    head = step(hand, angle, length + r)
    return [("line", [hand, step(hand, angle, length)]), ("dot", head, r)]


def gloves(j):
    return [("dot", h, 1.6) for h in j["hands"]]


def stopwatch(c, r=3.2):
    """A stopwatch: ring, crown, and one hand."""
    return [("ring", c, r), ("line", [(c[0], c[1] - r - 1.0), (c[0], c[1] - r - 1.6)]),
            ("line", [(c[0] - 1.2, c[1] - r - 1.8), (c[0] + 1.2, c[1] - r - 1.8)]),
            ("line", [c, step(c, 60, r - 1.6)])]


def speed_lines(x, ys, length=2.6):
    return [("line", [(x, y), (x + length, y)]) for y in ys]


def mirror(els, cx=12.0):
    out = []
    for e in els:
        if e[0] == "line":
            out.append(("line", [(2 * cx - x, y) for x, y in e[1]]))
        elif e[0] == "arc":
            (x, y), r, a0, a1 = e[1], e[2], e[3], e[4]
            out.append(("arc", (2 * cx - x, y), r, 180 - a1, 180 - a0))
        else:
            out.append((e[0], (2 * cx - e[1][0], e[1][1])) + tuple(e[2:]))
    return out


def run_pose(hip=(11.0, 12.6), torso=78, head=None):
    return figure(hip, torso=torso, head=head, arms=((-55, 25), (-125, -95)),
                  legs=((-25, -105), (-120, -175)))


def walk_pose(hip=(11.0, STAND + 0.3), arms=((-70, -50), (-112, -100))):
    return figure(hip, torso=88, arms=arms, legs=((-68, -96), (-112, -104)))


def couple(left, right, cx=12.0):
    """Two dancers: `left` drawn as usual, `right` drawn facing right then mirrored."""
    return left + mirror(right, cx)


# ---- cardio -----------------------------------------------------------------------------

def treadmill_base(incline=0.0):
    y0 = FLOOR - 0.4
    belt = [("line", [(3.4, y0), (17.4, y0 - incline)])]
    post = [("line", [(17.4, y0 - incline), (19.6, 9.6), (16.8, 9.6)])]
    return belt + post


@glyph("treadmill")
def treadmill():
    f, j = run_pose(hip=(9.2, 11.6))
    return treadmill_base() + [e for e in f]


@glyph("treadmill-walk")
def treadmill_walk():
    f, j = walk_pose(hip=(9.4, STAND - 1.0))
    return treadmill_base(incline=2.2) + f


@glyph("walking")
def walking():
    f, j = walk_pose()
    return f


@glyph("hiking")
def hiking():
    # walking uphill with a pole
    hip = (10.0, STAND - 0.8)
    f, j = figure(hip, torso=80, head=78, arms=((-50, -10), (-120, -100)),
                  legs=((-50, -92), (-116, -104)))
    h = j["hands"][0]
    return f + [("line", [(3.0, FLOOR), (21.0, 16.6)]), ("line", [h, (h[0] + 1.0, 18.4)])]


def bike_rider(seat, bars, crank, torso=36, head=None):
    return figure((seat[0], seat[1] - 0.6), torso=torso, head=head, arms=(("to", bars, -1),),
                  legs=(("to", (crank[0] + 1.0, crank[1] - 0.4), -1),))


@glyph("stationary-bike")
def stationary_bike():
    crank = (11.6, 16.6)
    seat, bars = (9.6, 11.4), (16.4, 11.0)
    frame = [("line", [(4.4, FLOOR), (19.6, FLOOR)]), ("line", [(11.6, FLOOR), crank, seat]),
             ("line", [crank, (16.0, 12.4), (16.6, FLOOR)]), ("ring", (16.0, 17.2), 2.2)]
    f, j = bike_rider(seat, bars, crank)
    return frame + f


@glyph("spin-bike")
def spin_bike():
    # out of the saddle, standing on the pedals
    crank = (11.0, 16.6)
    seat, bars = (8.4, 12.4), (16.6, 10.6)
    frame = [("line", [(4.4, FLOOR), (19.6, FLOOR)]), ("line", [(11.0, FLOOR), crank, seat]),
             ("line", [crank, (16.2, 12.0), (16.8, FLOOR)]), ("ring", (16.2, 17.2), 2.2)]
    hip = (10.2, 9.8)
    f, j = figure(hip, torso=30, head=30, arms=(("to", bars, -1),),
                  legs=(("to", (crank[0] + 1.0, crank[1] - 0.4), -1),))
    return frame + f


@glyph("assault-bike")
def assault_bike():
    # a fan for a front wheel, arms pushing the moving handles
    crank = (10.6, 16.6)
    seat = (8.6, 11.4)
    fan = (17.2, 16.4)
    f, j = figure((seat[0], seat[1] - 0.6), torso=70, head=74, arms=(("to", (14.8, 9.6), -1),),
                  legs=(("to", (crank[0] + 1.0, crank[1] - 0.4), -1),))
    h = j["hands"][0]
    frame = [("line", [(4.4, FLOOR), (20.4, FLOOR)]), ("line", [(10.6, FLOOR), crank, seat]),
             ("line", [crank, fan]), ("ring", fan, 3.0), ("line", [h, (fan[0] - 0.6, fan[1] - 3.2)])]
    return frame + f


@glyph("rowing")
def rowing():
    # the finish: legs long, leaning back a little, handle pulled to the ribs
    hip = (7.8, 16.4)
    f, j = figure(hip, torso=104, head=96, arms=((-140, 10),), legs=((10, -6),))
    h = j["hands"][0]
    fly = (19.4, 15.6)
    return [("line", [(3.4, 18.6), (19.4, 18.6), (19.4, FLOOR)]), ("ring", fly, 2.0),
            ("line", [h, (fly[0] - 2.0, fly[1])])] + f


@glyph("elliptical")
def elliptical():
    hip = (10.4, STAND - 2.2)
    f, j = figure(hip, torso=86, arms=(("to", (14.6, 9.6), -1),), legs=((-60, -100), (-114, -96)))
    h = j["hands"][0]
    ff = j["feet"]
    return f + [("line", [h, (15.6, 8.0)]), ("line", [(h[0] + 0.4, h[1] + 0.8), (17.4, FLOOR)]),
                ("line", [(3.6, FLOOR), (20.4, FLOOR)])] + \
        [("line", [(x - 1.2, y + 0.6), (x + 1.2, y + 0.6)]) for x, y in ff]


@glyph("stair-climber")
def stair_climber():
    steps = [("line", [(3.0, FLOOR), (3.0, 18.0), (8.0, 18.0), (8.0, 15.0), (13.0, 15.0), (13.0, 12.0), (19.0, 12.0)])]
    hip = (9.4, 9.2)
    f, j = figure(hip, torso=80, head=80, arms=((-40, -20), (-130, -100)),
                  legs=(("to", (11.4, 14.0), 1), ("to", (6.2, 17.0), -1)))
    return steps + f


@glyph("jump-rope")
def jump_rope():
    # front view, hopping, the rope arcing over the head
    hip = (12.0, STAND - 0.6)
    f, j = figure(hip, front=True, arms=((-140, -80), (-40, -100)),
                  legs=((-94, -90), (-86, -90)))
    a, b = j["hands"]
    pts = []
    import math
    for i in range(25):
        t = math.pi * i / 24
        pts.append((12.0 - (12.0 - a[0] + 1.6) * math.cos(t), a[1] - (a[1] - 2.6) * math.sin(t)))
    return f + [("line", pts)]


@glyph("hiit")
def hiit():
    # all-out effort against the interval clock
    f, j = run_pose(hip=(8.0, 12.0), torso=70, head=64)
    return f + stopwatch((18.0, 15.6), 2.8)


# ---- mobility ---------------------------------------------------------------------------

@glyph("stretching")
def stretching():
    # standing quad stretch: heel drawn up behind, the hand holding the foot, the other arm forward
    hip = (11.2, STAND)
    knee_dir, shin_dir = -110, 120
    knee = step(hip, knee_dir, THIGH)
    foot = step(knee, shin_dir, SHIN)
    f, j = figure(hip, torso=90, head=84, arms=((30, 30), ("to", (foot[0] + 0.2, foot[1] - 0.2), -1)),
                  legs=((-90, -90), (knee_dir, shin_dir)))
    return f


@glyph("foam-rolling")
def foam_rolling():
    # propped on the hands, calves on the roller
    hip = (8.8, ON - 2.6)
    f, j = figure(hip, torso=150, head=120, arms=(("to", (4.6, ON), 1),), legs=((-6, -4),))
    return mat() + f + [("ring", (14.6, ON - 2.6), 1.6)]


@glyph("pilates")
def pilates():
    # the hundred: head and shoulders curled up, legs raised long, arms reaching
    hip = (11.4, ON)
    f, j = figure(hip, torso=160, head=170, arms=((-24, -10),), legs=((42, 42),))
    return mat() + f


# ---- sport ---------------------------------------------------------------------------------

@glyph("basketball")
def basketball():
    # jump shot: ball held up beside the head, the hoop ahead
    hip = (8.4, STAND + 0.4)
    f, j = figure(hip, torso=90, head=56, arms=((40, 70),), legs=((-94, -96), (-80, -96)))
    h = j["hands"][0]
    return f + ball((h[0] + 1.4, h[1] - 1.4), 2.0) + \
        [("line", [(20.6, 3.0), (20.6, 10.0)]), ("line", [(16.0, 8.2), (20.6, 8.2)])]


@glyph("football")
def football():
    # kicking the ball
    hip = (10.0, STAND)
    f, j = figure(hip, torso=100, head=86, arms=((-150, -170), (-40, -20)),
                  legs=((-104, -90), (-30, -20)))
    ft = j["feet"][1]
    return f + ball((ft[0] + 2.6, ft[1] + 0.6), 2.0)


@glyph("tennis")
def tennis():
    # forehand: racket swung through at the side
    hip = (9.0, STAND)
    f, j = figure(hip, torso=86, head=80, arms=((-20, 30), (-140, -120)),
                  legs=((-70, -96), (-110, -96)))
    h = j["hands"][0]
    return f + racket(h, 60)


@glyph("badminton")
def badminton():
    # overhead smash: racket high, shuttle above
    hip = (9.0, STAND + 0.8)
    f, j = figure(hip, torso=96, head=60, arms=((40, 60), (-60, -30)),
                  legs=((-80, -100), (-110, -150)))
    h = j["hands"][0]
    shuttle = (19.0, 5.0)
    return f + racket(h, 30, length=1.6, r=1.8) + [("dot", shuttle, 1.2),
                                                   ("line", [(shuttle[0] + 0.6, shuttle[1] + 0.8), (shuttle[0] + 2.0, shuttle[1] + 2.0)])]


@glyph("cricket")
def cricket():
    # batter at the crease, stumps behind
    hip = (11.0, STAND)
    f, j = figure(hip, torso=74, head=60, arms=(("to", (14.4, 13.4), 1),),
                  legs=((-80, -94), (-104, -94)))
    h = j["hands"][0]
    stumps = [("line", [(x, FLOOR), (x, 13.0)]) for x in (3.4, 5.6)]
    return f + stumps + [("line", [h, (17.4, 19.6)])]


@glyph("climbing")
def climbing():
    # seen from behind on the wall: reaching for holds, roped from above
    hip = (12.0, 14.0)
    f, j = figure(hip, front=True, arms=((124, 106), (30, 60)),
                  legs=(("to", (7.2, 18.6), -1), ("to", (16.6, 20.2), 1)))
    return f + [("line", [(16.4, 2.4), (16.4, 12.0), (12.0, hip[1])])]


@glyph("martial-arts")
def martial_arts():
    # side kick at full extension
    hip = (9.4, STAND - 0.6)
    f, j = figure(hip, torso=120, head=96, arms=((40, 70), (-150, 160)),
                  legs=((-100, -90), (4, 4)))
    return f


# ---- dance -----------------------------------------------------------------------------------

@glyph("dance")
def dance_():
    hip = (11.0, FLOOR - THIGH - SHIN + 0.4)
    f, j = figure(hip, front=True, torso=96,
                  arms=((140, 100), (10, -30)),
                  legs=(("to", (10.0, FLOOR), -1), (-30, -10)))
    return f


@glyph("zumba")
def zumba():
    # one fist pumping up, one knee lifted
    hip = (12.0, STAND - 1.2)
    f, j = figure(hip, front=True, arms=((120, 80), (-30, 60)),
                  legs=((-96, -90), (-30, -100)))
    return f


@glyph("hip-hop-dance")
def hip_hop_dance():
    # low, wide stance, one arm pointing across, the other bent
    hip = (11.6, STAND + 2.0)
    f, j = figure(hip, front=True, torso=84,
                  arms=((200, 200), (60, 150)),
                  legs=(("to", (6.0, FLOOR), 1), ("to", (17.0, FLOOR), -1)))
    return f


@glyph("ballet")
def ballet():
    # arabesque: on one leg, the other straight back and high, arms long
    hip = (11.0, STAND)
    f, j = figure(hip, torso=86, head=80, arms=((30, 30), (160, 160)),
                  legs=((-90, -90), (170, 170)))
    return f


@glyph("bollywood-dance")
def bollywood_dance():
    # hands up twisting at the wrists, hip out, one knee bent forward
    hip = (11.4, STAND + 0.6)
    f, j = figure(hip, front=True, torso=100,
                  arms=((110, 60), (60, 120)),
                  legs=(("to", (10.6, FLOOR), -1), ("to", (15.4, FLOOR), 1)))
    return f


def _dancer(hip, arms, legs, torso=90, head=None):
    f, j = figure(hip, torso=torso, head=head, arms=arms, legs=legs)
    return f


@glyph("salsa")
def salsa():
    # one partner turns under the raised joined hands
    left = _dancer((7.0, STAND), ((40, 60),), ((-80, -92), (-100, -96)))
    right = _dancer((7.0, STAND), ((60, 90),), ((-86, -90), (-94, -90)), torso=96)
    return couple(left, right)


@glyph("bachata")
def bachata():
    # close hold, hips moving, joined hands low to the side
    left = _dancer((8.6, STAND), ((-10, -40),), ((-78, -96), (-100, -92)), torso=84)
    right = _dancer((8.6, STAND), ((-30, 0),), ((-80, -92), (-104, -96)), torso=84)
    return couple(left, right)


@glyph("kizomba")
def kizomba():
    # a close embrace, leaning into each other
    left = _dancer((8.4, STAND), ((20, -10),), ((-80, -94), (-104, -94)), torso=76, head=70)
    right = _dancer((8.4, STAND), ((40, 10),), ((-84, -92), (-100, -92)), torso=76, head=70)
    return couple(left, right)


@glyph("tango")
def tango():
    # chest to chest, one dancer's leg extended back in a long line
    left = _dancer((7.6, STAND), ((50, 30),), ((-70, -90), (-150, -170)), torso=80, head=70)
    right = _dancer((8.0, STAND - 0.4), ((20, -10),), ((-92, -90), (-60, -90)), torso=100, head=90)
    return couple(left, right)


@glyph("waltz")
def waltz():
    # ballroom frame: upright, joined hands extended up and out
    left = _dancer((8.4, STAND), ((140, 100), (-10, 20)), ((-84, -92), (-100, -96)), torso=92, head=96)
    right = _dancer((8.4, STAND), ((-10, 20),), ((-90, -90), (-80, -92)), torso=92, head=96)
    return couple(left, right)


@glyph("kathak")
def kathak():
    # the spin: one arm up, one out, motion arcs around the legs
    hip = (12.0, STAND)
    f, j = figure(hip, front=True, arms=((110, 96), (-4, -4)),
                  legs=((-96, -90), (-84, -90)))
    return f + [("arc", (12.0, 15.4), 7.0, 200, 250), ("arc", (12.0, 15.4), 7.0, 290, 340)]


@glyph("bhangra")
def bhangra():
    # both arms thrown up, one knee lifted high
    hip = (12.0, STAND - 0.8)
    f, j = figure(hip, front=True, arms=((130, 100), (50, 80)),
                  legs=((-96, -90), (-10, -100)))
    return f


@glyph("barre")
def barre():
    # one hand on the barre, the leg lifted out to the side
    rail = [("line", [(3.0, 10.6), (9.0, 10.6)]), ("line", [(4.4, 10.6), (4.4, FLOOR)])]
    hip = (12.0, STAND)
    f, j = figure(hip, torso=90, head=80, arms=(("to", (7.6, 10.6), 1), (60, 80)),
                  legs=((-90, -90), (-30, -30)))
    return rail + f


# ---- common: cardio --------------------------------------------------------------------------

@glyph("sprint")
def sprint():
    f, j = run_pose(hip=(12.0, 12.6), torso=62, head=56)
    return f + speed_lines(2.6, (9.0, 12.6, 16.2))


@glyph("marathon")
def marathon():
    # a runner on a long winding road
    f, j = run_pose(hip=(11.0, 11.2))
    road = [("line", [(3.0, FLOOR), (7.0, 19.6), (12.0, FLOOR), (17.0, 19.6), (21.0, FLOOR)])]
    return f + road


@glyph("trek")
def trek():
    # walking with a pole, a mountain behind
    hip = (8.6, STAND)
    f, j = figure(hip, torso=84, head=80, arms=((-50, -10), (-120, -100)),
                  legs=((-66, -96), (-112, -104)))
    h = j["hands"][0]
    return f + [("line", [h, (h[0] + 1.0, FLOOR)]), ("line", [(13.0, 11.0), (17.0, 4.6), (21.0, 11.0)])]


@glyph("tabata")
def tabata():
    return stopwatch((12.0, 13.4), 7.0) + [("line", [(12.0, 13.4), (12.0, 9.0)])]


# ---- common: combat sports ---------------------------------------------------------------

@glyph("boxing")
def boxing():
    # guard up, lead hand jabbing
    hip = (9.4, STAND)
    f, j = figure(hip, torso=84, head=74, arms=((0, 0), (-60, 100)),
                  legs=((-70, -96), (-112, -96)))
    return f + gloves(j)


@glyph("kickboxing")
def kickboxing():
    hip = (9.0, STAND - 0.4)
    f, j = figure(hip, torso=110, head=90, arms=((60, 120), (-40, 90)),
                  legs=((-100, -92), (20, 30)))
    return f + gloves(j)


@glyph("muay-thai")
def muay_thai():
    # knee strike driven up, hands high
    hip = (10.4, STAND - 0.6)
    f, j = figure(hip, torso=96, head=76, arms=((30, 10),),
                  legs=((-100, -92), (34, -116)))
    return f + gloves(j)


@glyph("karate")
def karate():
    # front stance, straight punch, the other fist chambered at the hip
    hip = (10.6, STAND + 0.8)
    f, j = figure(hip, torso=90, head=86, arms=((4, 0), (-150, 30)),
                  legs=((-50, -90), ("to", (4.6, FLOOR), -1)))
    return f + [("dot", j["hands"][0], 1.3)]


@glyph("taekwondo")
def taekwondo():
    # head-high kick
    hip = (8.4, STAND - 0.4)
    f, j = figure(hip, torso=118, head=100, arms=((-60, -20), (-160, -120)),
                  legs=((-96, -90), (50, 54)))
    return f


@glyph("mma")
def mma():
    # low fighting crouch, gloves forward, ready to shoot
    hip = (9.4, STAND + 1.2)
    f, j = figure(hip, torso=56, head=50, arms=((-10, 30), (-40, 40)),
                  legs=(("to", (13.0, FLOOR), 1), ("to", (5.0, FLOOR), -1)))
    return f + gloves(j)


@glyph("judo")
def judo():
    # two players gripping each other's jackets, leaning in
    left = _dancer((7.0, STAND), ((10, 40),), ((-74, -92), (-104, -92)), torso=74, head=64)
    right = _dancer((7.0, STAND), ((0, 50),), ((-70, -92), (-108, -92)), torso=74, head=64)
    return couple(left, right)


@glyph("wrestling")
def wrestling():
    # two wrestlers crouched low, heads together, arms locked
    left = _dancer((5.6, STAND + 1.6), ((-10, 20),), (("to", (8.0, FLOOR), 1), ("to", (2.8, FLOOR), -1)),
                   torso=36, head=20)
    right = _dancer((5.6, STAND + 1.6), ((10, 20),), (("to", (8.0, FLOOR), 1), ("to", (2.8, FLOOR), -1)),
                    torso=36, head=20)
    return couple(left, right)


@glyph("bjj")
def bjj():
    # on the mat: one player on their back with the guard up, the other kneeling in
    bottom, _ = figure((8.6, ON), torso=180, head=180, arms=((60, 20),), legs=((40, -10),))
    top, _ = figure((17.0, ON - THIGH), torso=110, head=150, arms=((180, 200),), legs=((-90, 0),))
    return mat() + bottom + top


@glyph("jujitsu")
def jujitsu():
    # a shoulder throw: the partner lifted and laid across the thrower's shoulders
    hip = (11.6, STAND)
    thrower, j = figure(hip, torso=84, head=30, arms=((130, 60), (50, 120)),
                        legs=(("to", (9.4, FLOOR), 1), ("to", (14.4, FLOOR), -1)))
    s = j["shoulder"]
    over, _ = figure((s[0] - 4.6, s[1] - 2.0), torso=-4, head=-30, arms=((-100, -100),),
                     legs=((176, 150),))
    return thrower + over


@glyph("aikido")
def aikido():
    # a wrist lock: one person leads the arm down in an arc, the other folds forward
    tori, j = figure((6.6, STAND), torso=94, head=84, arms=(("to", (12.6, 14.4), 1),),
                     legs=((-70, -96), (-110, -96)))
    h = j["hands"][0]
    uke, _ = figure((17.8, STAND), torso=150, head=200, arms=(("to", (h[0] + 0.6, h[1] - 0.6), -1),),
                    legs=((-80, -94), (-100, -94)))
    return tori + uke + [("arc", (12.0, 12.6), 5.6, 60, 120)]


@glyph("kung-fu")
def kung_fu():
    # horse stance, front view: one palm pushed out to the side, the other fist at the hip
    hip = (10.4, STAND + 2.6)
    f, j = figure(hip, front=True, arms=((-120, 30), (0, 0)),
                  legs=(("to", (4.6, FLOOR), 1), ("to", (16.2, FLOOR), -1)))
    h = j["hands"][1]
    return f + [("line", [(h[0], h[1] - 1.4), (h[0], h[1] + 1.4)])]


@glyph("capoeira")
def capoeira():
    # meia lua: both hands down on the floor, one leg sweeping high in a half moon
    hip = (11.0, 11.0)
    f, j = figure(hip, torso=-130, head=-120, arms=(("to", (6.0, FLOOR), 1),),
                  legs=(("to", (13.4, FLOOR), -1), (60, 74)))
    return f + [("line", [(4.0, FLOOR), (16.0, FLOOR)]), ("arc", hip, 8.4, 20, 50)]


@glyph("krav-maga")
def krav_maga():
    # one forearm up to block, the other driving a palm strike, impact marks at the palm
    hip = (9.4, STAND)
    f, j = figure(hip, torso=86, head=78, arms=((60, 130), (0, 4)),
                  legs=((-70, -96), (-112, -96)))
    h = j["hands"][1]
    return f + [("line", [step(h, a, 1.6), step(h, a, 2.8)]) for a in (40, 0, -40)]


@glyph("kendo")
def kendo():
    # stepping in with the sword raised for a head strike
    hip = (7.6, STAND)
    f, j = figure(hip, torso=86, head=74, arms=((20, 40),),
                  legs=((-66, -96), (-112, -96)))
    h = j["hands"][0]
    return f + [("line", [step(h, 215, 1.6), step(h, 35, 7.0)])]


@glyph("fencing")
def fencing():
    # the lunge: front knee over the foot, sword arm straight, back arm curved up
    hip = (8.6, STAND + 2.6)
    f, j = figure(hip, torso=84, head=80, arms=((4, 4), (140, 70)),
                  legs=(("to", (13.0, FLOOR), 1), ("to", (2.8, FLOOR), -1)))
    h = j["hands"][0]
    return f + [("line", [h, step(h, 0, 6.6)]), ("line", [(h[0] + 0.6, h[1] - 1.3), (h[0] + 0.6, h[1] + 1.3)])]


@glyph("sumo")
def sumo():
    # front view: the low, wide stance, hands on the knees, the belt at the hips
    hip = (12.0, FLOOR - SHIN - 1.0)
    f, j = figure(hip, front=True, arms=(("to", (8.4, hip[1] + 0.6), 1), ("to", (15.6, hip[1] + 0.6), -1)),
                  legs=((205, -112), (-25, -68)))
    return f + [("line", [(9.4, hip[1] - 0.6), (14.6, hip[1] - 0.6)])]


@glyph("punching-bag")
def punching_bag():
    # a heavy bag on a chain, a gloved punch landing on it
    bag = [("line", [(17.6, 7.6), (17.6, 17.0)])] + [("dot", (17.6, y), 2.6) for y in (9.0, 11.4, 13.8, 16.0)]
    chain = [("line", [(17.6, 2.4), (17.6, 6.4)])]
    hip = (8.6, STAND)
    f, j = figure(hip, torso=84, head=74, arms=(("to", (14.6, 11.0), -1), (-60, 100)),
                  legs=((-70, -96), (-112, -96)))
    return bag + chain + f + gloves(j)


# ---- common: ball and racket sports -----------------------------------------------------------

@glyph("soccer")
def soccer():
    return football()


@glyph("futsal")
def futsal():
    # a kick at a small goal
    hip = (7.6, STAND)
    f, j = figure(hip, torso=100, head=86, arms=((-150, -170), (-40, -20)),
                  legs=((-104, -90), (-30, -20)))
    ft = j["feet"][1]
    goal = [("line", [(15.4, FLOOR), (15.4, 12.6), (21.0, 12.6), (21.0, FLOOR)])]
    return f + ball((ft[0] + 2.2, ft[1] + 0.6), 1.7) + goal


@glyph("volleyball")
def volleyball():
    # spike: jumping, hitting arm high, ball above the net
    hip = (8.4, STAND - 0.4)
    f, j = figure(hip, torso=96, head=64, arms=((50, 50), (-120, -150)),
                  legs=((-80, -120), (-104, -140)))
    h = j["hands"][0]
    return f + ball((h[0] + 2.0, h[1] - 1.4), 1.9) + [("line", [(18.6, 9.6), (18.6, FLOOR)]),
                                                      ("line", [(17.0, 9.6), (20.4, 9.6)])]


@glyph("table-tennis")
def table_tennis():
    hip = (8.4, STAND)
    f, j = figure(hip, torso=72, head=64, arms=((-10, 40), (-120, -100)),
                  legs=((-76, -96), (-108, -96)))
    h = j["hands"][0]
    table = [("line", [(13.6, 14.6), (21.0, 14.6)]), ("line", [(15.4, 14.6), (15.4, FLOOR)]),
             ("line", [(19.6, 14.6), (19.6, FLOOR)])]
    return f + paddle(h, 70, r=1.8) + table + ball((18.6, 9.6), 1.1)


@glyph("squash")
def squash():
    # swinging at the front wall
    hip = (8.0, STAND)
    f, j = figure(hip, torso=78, head=70, arms=((10, 70), (-140, -120)),
                  legs=((-66, -96), (-112, -96)))
    h = j["hands"][0]
    return f + racket(h, 45, length=2.0, r=1.9) + [("line", [(20.4, 2.6), (20.4, FLOOR)])] + ball((17.0, 12.0), 1.1)


@glyph("padel")
def padel():
    # solid paddle, glass back wall, the net
    hip = (11.0, STAND)
    f, j = figure(hip, torso=86, head=78, arms=((-10, 50), (-140, -120)),
                  legs=((-70, -96), (-110, -96)))
    h = j["hands"][0]
    return f + paddle(h, 70) + [("line", [(3.6, 5.0), (3.6, FLOOR)]),
                                ("line", [(19.6, 15.0), (19.6, FLOOR)])]


@glyph("pickleball")
def pickleball():
    # solid paddle low, a dink over the low net
    hip = (8.4, STAND + 0.8)
    f, j = figure(hip, torso=74, head=60, arms=((-40, -10), (-130, -110)),
                  legs=((-60, -96), (-114, -96)))
    h = j["hands"][0]
    return f + paddle(h, 0, length=1.2, r=1.9) + [("line", [(18.0, 15.4), (18.0, FLOOR)]),
                                                  ("line", [(15.6, 15.4), (20.6, 15.4)])] + ball((17.2, 10.6), 1.2)


@glyph("golf")
def golf():
    # address: bent at the hips, club down to the ball, the flag far off
    hip = (8.2, STAND + 0.2)
    f, j = figure(hip, torso=60, head=40, arms=(("to", (11.6, 15.6), 1),),
                  legs=((-96, -90),))
    h = j["hands"][0]
    flag = [("line", [(19.6, FLOOR), (19.6, 4.0)]), ("line", [(19.6, 4.0), (16.4, 5.6), (19.6, 7.2)])]
    return f + [("line", [h, (13.4, FLOOR - 0.4)])] + ball((15.4, FLOOR - 0.6), 1.2) + flag


# ---- common: wall, board, snow ------------------------------------------------------------------

@glyph("bouldering")
def bouldering():
    # seen from behind, low on the wall, the crash pad underneath
    hip = (12.0, 13.0)
    f, j = figure(hip, front=True, arms=((124, 106), (30, 60)),
                  legs=(("to", (7.2, 18.0), -1), ("to", (16.6, 18.4), 1)))
    return f + [("line", [(4.0, FLOOR), (20.0, FLOOR)])]


@glyph("skateboarding")
def skateboarding():
    hip = (11.0, STAND - 0.8)
    f, j = figure(hip, front=False, torso=80, head=70, arms=((170, 190), (0, -20)),
                  legs=((-60, -110), (-120, -70)))
    return f + [("line", [(5.4, 19.0), (17.0, 19.0)]), ("dot", (7.6, 20.8), 1.1), ("dot", (14.8, 20.8), 1.1)]


@glyph("skating")
def skating():
    # speed skater: deep crouch, one leg pushed out behind, blade under the foot
    hip = (9.4, STAND + 1.6)
    f, j = figure(hip, torso=20, head=14, arms=((-160, -170),),
                  legs=(("to", (12.0, FLOOR - 1.2), 1), (-160, -170)))
    ft = j["feet"][0]
    return f + [("line", [(ft[0] - 2.4, FLOOR), (ft[0] + 2.8, FLOOR)])]


@glyph("skiing")
def skiing():
    # downhill tuck, skis along the slope, poles back
    slope = -18
    hip = (9.6, 12.0)
    f, j = figure(hip, torso=50, head=40, arms=((-30, -60),),
                  legs=(("to", (12.4, 17.2), 1),))
    ft = j["feet"][0]
    h = j["hands"][0]
    return f + [("line", [step(ft, 180 + slope, 6.6), step(ft, slope, 5.0)]),
                ("line", [h, (h[0] - 6.0, h[1] + 3.0)])]


# ---- common: calm -----------------------------------------------------------------------

def _seated_front(arms):
    hip = (12.0, 15.8)
    f, j = figure(hip, front=True, arms=arms, legs=())
    legs = [("line", [hip, (6.0, 18.0), (13.8, 19.8)]), ("line", [hip, (18.0, 18.0), (10.2, 19.8)])]
    return f + legs, j


@glyph("meditation")
def meditation():
    f, j = _seated_front(arms=(("to", (6.8, 16.4), 1), ("to", (17.2, 16.4), -1)))
    h = j["head"]
    return mat() + f + [("arc", h, 4.2, 30, 150)]


@glyph("breathing")
def breathing():
    # kneeling, breath flowing out in front of the face
    knee = (8.4, ON)
    hip = (6.4, ON - 1.6)
    f, j = figure(hip, torso=90, head=90, arms=((-70, -30),), legs=(("to", (11.4, ON), 1),))
    h = j["head"]
    waves = []
    for i, y in enumerate((h[1] - 1.6, h[1] + 1.6)):
        waves.append(("line", [(h[0] + 3.4, y), (h[0] + 5.6, y - 1.0), (h[0] + 7.8, y), (h[0] + 10.0, y - 1.0)]))
    return mat() + f + waves
