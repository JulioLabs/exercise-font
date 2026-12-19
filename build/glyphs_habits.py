"""Habits: things people tick off each day, drawn as objects instead of figures.

Habits to quit are named `no-*` and go through `no()`: the object with a slash
struck through it, with clear space on both sides so it stays readable at 16 px.
Keep details of those objects away from the top-left to bottom-right diagonal.
"""
from math import cos, sin, pi, radians

from glyphs import glyph
from parts import step

SLASH = [(3.6, 3.6), (20.4, 20.4)]
GAP = 1.2


# ---- shapes -------------------------------------------------------------------------

def solid(pts):
    """A filled shape with corners rounded by 1 (so it ends 1 unit outside `pts`)."""
    return [("fill", pts), ("line", list(pts) + [pts[0]])]


def outline(pts):
    return [("line", list(pts) + [pts[0]])]


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def bez(p0, p1, p2, p3, k=10):
    out = []
    for i in range(k + 1):
        t = i / k
        a, b, c, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0],
                    a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def oval(c, rx, ry, rot=0.0, k=28):
    out = []
    for i in range(k):
        t = 2 * pi * i / k
        x, y, r = rx * cos(t), ry * sin(t), radians(rot)
        out.append((c[0] + x * cos(r) + y * sin(r), c[1] - x * sin(r) + y * cos(r)))
    return out


def curve(c, r, a0, a1, k=14):
    """Points along an arc, to build shapes from."""
    return [step(c, a0 + (a1 - a0) * i / k, r) for i in range(k + 1)]


def heart(c, s):
    """A heart about 2*s wide."""
    out = []
    for i in range(36):
        t = 2 * pi * i / 36
        out.append((c[0] + s * sin(t) ** 3,
                    c[1] - s * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) / 16))
    return out


def leaf(a, b, fat=0.5):
    """A pointed leaf from a to b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    nx, ny = -dy * fat, dx * fat
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return (bez(a, (m[0] + nx, m[1] + ny), (m[0] + nx, m[1] + ny), b)
            + bez(b, (m[0] - nx, m[1] - ny), (m[0] - nx, m[1] - ny), a)[1:-1])


def drop(c, r):
    """A water drop: round below, pointed above."""
    return curve(c, r, 150, 390, 18) + [(c[0], c[1] - 2.3 * r)]


def no(els):
    """Struck through: a habit to quit."""
    return els + [("cut", SLASH, 2 + 2 * GAP), ("line", SLASH)]


# ---- fallback -------------------------------------------------------------------------

@glyph("category-habits")
def category_habits():
    # the daily loop: a circular arrow around a tick
    c, r = (12.0, 12.0), 9.0
    tip = step(c, 40, r)
    return [("arc", c, r, 40, 345), ("line", [(tip[0] + 0.2, tip[1] - 4.0), tip, (tip[0] - 4.0, tip[1] + 0.2)]),
            ("line", [(8.2, 12.4), (11.0, 15.2), (16.0, 9.6)])]


# ---- food and drink ---------------------------------------------------------------------

@glyph("water")
def water():
    # a tall glass, two thirds full
    level = bez((6.6, 10.4), (9.4, 8.4), (13.0, 12.6), (17.4, 10.0))
    return [("line", [(5.4, 3.0), (7.2, 21.0), (16.8, 21.0), (18.6, 3.0)]),
            ("fill", level + [(16.8, 21.0), (7.2, 21.0)])]


@glyph("diet")
def diet():
    # a bowl heaped with greens
    bowl = [(3.4, 13.4), (20.6, 13.4)] + curve((12.0, 13.4), 8.6, 345, 195)
    return solid(bowl) + [("line", [(9.0, 21.0), (15.0, 21.0)]),
                          ("fill", leaf((9.6, 11.2), (4.6, 4.2), 0.42)),
                          ("fill", leaf((12.2, 11.2), (13.2, 2.2), 0.38)),
                          ("dot", (17.2, 8.6), 2.4)]


@glyph("fruit")
def fruit():
    # an apple with a leaf
    right = bez((12.0, 8.0), (16.0, 5.4), (20.4, 8.0), (19.8, 12.6)) + \
        bez((19.8, 12.6), (19.2, 17.6), (15.6, 22.6), (12.0, 20.2))[1:]
    left = [(24.0 - x, y) for x, y in reversed(right)][1:-1]
    return solid(right + left) + [("cut", [(12.0, 8.4), (12.0, 5.0)], 3.6), ("line", [(12.0, 8.6), (11.6, 4.6)]),
                                  ("fill", leaf((13.4, 5.6), (18.6, 2.0), 0.42))]


@glyph("vegetables")
def vegetables():
    # a carrot, point down to the left, with its green top
    body = [(11.2, 8.0)] + bez((11.2, 8.0), (13.2, 7.0), (17.0, 10.8), (16.0, 12.8))[1:] + [(4.0, 20.0)]
    return solid(body) + [("line", [(15.0, 9.0), (15.4, 3.4)]), ("line", [(15.0, 9.0), (19.6, 4.4)]),
                          ("line", [(15.0, 9.0), (20.6, 8.6)]),
                          ("cut", [(9.0, 11.8), (11.4, 14.2)], 1.2), ("cut", [(8.2, 18.6), (6.4, 16.8)], 1.2)]


@glyph("cooking")
def cooking():
    # a pot on the stove, steam rising
    return solid(rect(6.0, 13.4, 18.0, 20.0)) + [
        ("line", [(3.0, 14.6), (21.0, 14.6)]),
        ("line", bez((9.0, 9.4), (6.8, 7.4), (11.2, 5.6), (9.0, 3.0))),
        ("line", bez((15.0, 9.4), (12.8, 7.4), (17.2, 5.6), (15.0, 3.0)))]


@glyph("fasting")
def fasting():
    # a fork and a clock: only eating inside a window of time
    c, r = (15.4, 12.0), 5.6
    return [("line", [(3.0, 3.0), (3.0, 7.0), (5.2, 9.2), (7.4, 7.0), (7.4, 3.0)]), ("line", [(5.2, 9.2), (5.2, 21.0)]),
            ("ring", c, r), ("line", [(c[0], c[1] - 2.8), c, (c[0] + 2.2, c[1] + 1.4)])]


# ---- rest and routine ----------------------------------------------------------------------

@glyph("sleep")
def sleep():
    # a crescent moon and two Zs
    return [("dot", (10.0, 13.8), 8.0), ("cutdot", (14.6, 9.8), 7.8),
            ("line", [(12.6, 9.4), (16.6, 9.4), (12.6, 13.8), (16.6, 13.8)]),
            ("line", [(17.8, 3.2), (20.8, 3.2), (17.8, 6.6), (20.8, 6.6)])]


@glyph("wake-early")
def wake_early():
    # an alarm clock with two bells
    c = (12.0, 13.0)
    return [("ring", c, 7.0), ("line", [(12.0, 9.2), c, (15.0, 14.6)]),
            ("line", [(3.2, 6.8), (6.8, 3.4)]), ("line", [(20.8, 6.8), (17.2, 3.4)]),
            ("line", [(6.6, 18.6), (5.0, 21.0)]), ("line", [(17.4, 18.6), (19.0, 21.0)])]


@glyph("make-bed")
def make_bed():
    # a bed from the side: headboard, pillow, a smooth blanket
    blanket = [(10.6, 11.4)] + bez((10.6, 11.4), (16.0, 10.2), (21.0, 11.4), (21.0, 14.6))[1:]
    return [("line", [(3.0, 5.4), (3.0, 20.0)]), ("line", [(3.0, 17.6), (21.0, 17.6), (21.0, 20.0)]),
            ("dot", (6.6, 13.2), 1.9)] + solid(blanket + [(10.6, 14.6)])


@glyph("cold-shower")
def cold_shower():
    # a shower head, with a snowflake in the spray
    c = (14.8, 17.0)
    flake = [("line", [step(c, a, 4.0), step(c, a + 180, 4.0)]) for a in (90, 30, 150)]
    head = [(8.6, 8.6)] + curve((8.6, 8.6), 4.2, 180, 0)
    return [("line", [(3.0, 21.0), (3.0, 5.6), (4.4, 3.2), (7.0, 3.2), (8.6, 5.4)])] + solid(
        [(5.4, 9.0), (6.4, 6.8), (10.8, 6.8), (11.8, 9.0)]) + [("line", [(7.4, 13.2), (7.4, 15.2)]), ("line", [(7.4, 19.0), (7.4, 21.0)])] + flake


# ---- mind -----------------------------------------------------------------------------------

@glyph("journaling")
def journaling():
    # a page with writing on it and a pen across the corner
    pen = [(20.0, 8.0), (12.4, 17.4)]
    return outline(rect(4.0, 3.0, 16.0, 21.0)) + [
        ("line", [(8.0, 7.6), (12.0, 7.6)]), ("line", [(8.0, 11.6), (10.4, 11.6)]),
        ("cut", [pen[0], (11.6, 18.4)], 5.6), ("line", pen), ("line", [(20.4, 8.4), (13.0, 17.6)]),
        ("line", [(19.4, 7.6), (12.0, 16.8)]), ("fill", [(11.0, 16.2), (13.8, 18.4), (10.2, 20.2)])]


@glyph("reading")
def reading():
    # an open book
    right = bez((12.0, 6.4), (14.0, 4.4), (17.6, 4.0), (21.0, 4.6)) + [(21.0, 18.0)] + \
        bez((21.0, 18.0), (17.6, 17.4), (14.0, 17.8), (12.0, 19.8))[1:]
    left = [(24.0 - x, y) for x, y in right]
    return [("line", right), ("line", left), ("line", [(12.0, 6.4), (12.0, 19.8)])]


@glyph("learning")
def learning():
    # a graduation cap
    return solid([(12.0, 5.0), (21.0, 9.4), (12.0, 13.8), (3.0, 9.4)]) + [
        ("cut", [(3.0, 11.8), (12.0, 16.2), (21.0, 11.8)], 1.0),
        ("fill", [(6.0, 14.0), (12.0, 17.0), (18.0, 14.0), (18.0, 17.4)]
         + bez((18.0, 17.4), (15.6, 20.6), (8.4, 20.6), (6.0, 17.4))),
        ("line", [(21.0, 9.4), (21.0, 17.0)])]


@glyph("plan-day")
def plan_day():
    # a calendar page with a tick
    return outline(rect(3.6, 5.0, 20.4, 21.0)) + [
        ("fill", rect(3.6, 5.0, 20.4, 9.4)), ("line", [(8.0, 3.0), (8.0, 6.0)]), ("line", [(16.0, 3.0), (16.0, 6.0)]),
        ("line", [(8.4, 14.6), (11.0, 17.2), (15.8, 12.6)])]


@glyph("gratitude")
def gratitude():
    # a heart held in an open hand
    return [("fill", heart((12.0, 8.4), 6.4)),
            ("line", [(2.8, 15.6)] + bez((2.8, 15.6), (6.6, 22.6), (17.4, 22.6), (21.2, 15.6))[1:])]


# ---- body care --------------------------------------------------------------------------------

@glyph("vitamins")
def vitamins():
    # a two-part capsule, one half filled
    a, b = (7.6, 16.4), (16.4, 7.6)
    m = (12.0, 12.0)
    r = 4.4
    shell = curve(a, r, 135, 315) + curve(b, r, -45, 135)
    return outline(shell) + [("fill", curve(b, r, -45, 135) + [step(m, 135, r), step(m, -45, r)]),
                             ("line", [step(m, 135, r), step(m, -45, r)])]


@glyph("medication")
def medication():
    # a pill bottle with a cross on the label
    return [("line", [(7.0, 3.6), (17.0, 3.6)]), ("line", [(7.0, 4.4), (17.0, 4.4)])] + \
        solid(rect(6.0, 8.6, 18.0, 21.0)) + [("cut", [(12.0, 11.6), (12.0, 18.0)], 2.2), ("cut", [(8.8, 14.8), (15.2, 14.8)], 2.2)]


@glyph("brush-teeth")
def brush_teeth():
    # a toothbrush with a wave of toothpaste
    return [("line", [(3.0, 18.6), (21.0, 18.6)])] + [("line", [(x, 18.6), (x, 13.4)]) for x in (12.6, 15.4, 18.2, 21.0)] + \
        [("line", bez((12.4, 8.6), (14.4, 4.6), (17.6, 11.6), (20.8, 7.0))), ("dot", (8.0, 11.0), 1.5), ("dot", (5.4, 6.4), 1.2)]


@glyph("skincare")
def skincare():
    # a pump bottle with a drop on it
    return solid(rect(6.4, 11.6, 17.6, 21.0)) + [("line", [(12.0, 11.0), (12.0, 4.0)]), ("line", [(16.0, 4.0), (6.6, 4.0), (6.2, 5.8)]),
                                                 ("cutfill", drop((12.0, 17.4), 2.2))]


@glyph("sunlight")
def sunlight():
    # the sun
    c = (12.0, 12.0)
    return [("dot", c, 4.6)] + [("line", [step(c, a, 7.6), step(c, a, 9.0)]) for a in range(0, 360, 45)]


@glyph("weigh-in")
def weigh_in():
    # a bathroom scale with its dial
    return outline(rect(3.4, 3.4, 20.6, 20.6)) + [
        ("line", curve((12.0, 12.4), 5.0, 180, 0) + [(7.0, 12.4)]), ("line", [(12.0, 12.4), (13.6, 10.2)])]


@glyph("steps")
def steps():
    # two footprints, one ahead of the other
    out = []
    for cx, top, lean in ((7.0, 8.4, 6), (17.0, 3.2, -6)):
        out += [("fill", oval((cx, top + 4.6), 3.2, 4.8, lean)), ("dot", (cx + lean * 0.06, top + 12.2), 2.2)]
        out += [("cut", [(cx - 4.2, top + 9.4), (cx + 4.2, top + 9.4)], 1.0)]
    return out


# ---- home and people --------------------------------------------------------------------------------

@glyph("music-practice")
def music_practice():
    # a pair of beamed notes
    return [("fill", oval((6.6, 18.4), 3.6, 2.8, 20)), ("fill", oval((17.4, 16.4), 3.6, 2.8, 20)),
            ("line", [(9.0, 17.8), (9.0, 5.4), (19.8, 3.4), (19.8, 15.8)]), ("line", [(9.0, 8.4), (19.8, 6.4)])]


@glyph("save-money")
def save_money():
    # a piggy bank and a coin
    body = oval((11.4, 14.0), 7.4, 5.2)
    return [("fill", body), ("line", [(7.6, 17.0), (7.6, 21.0)]), ("line", [(15.0, 17.0), (15.0, 21.0)]),
            ("fill", [(13.6, 10.4), (18.2, 7.2), (17.8, 12.4)]), ("line", [(18.0, 14.6), (20.6, 14.6)]),
            ("line", [(4.6, 13.0), (3.0, 11.0)]), ("cutdot", (15.8, 12.8), 0.9),
            ("cut", [(8.6, 10.9), (11.8, 10.9)], 1.1), ("dot", (10.2, 5.0), 2.6)]


@glyph("tidy-up")
def tidy_up():
    # a broom
    return [("line", [(20.6, 3.4), (13.2, 10.8)])] + solid(
        [(10.8, 8.8), (15.2, 13.2), (11.4, 20.6), (3.4, 12.6)]) + [
        ("cut", [(8.2, 8.8), (15.2, 15.8)], 1.1), ("cut", [(9.4, 14.6), (6.0, 18.0)], 1.1),
        ("dot", (19.6, 19.6), 1.4)]


@glyph("call-family")
def call_family():
    # a phone handset and a heart
    c = (19.0, 5.0)
    return [("line", curve(c, 13.4, 188, 262, 16)), ("line", curve(c, 14.6, 190, 260, 16)), ("line", curve(c, 15.6, 194, 256, 16))] + \
        solid([(4.0, 4.2), (6.6, 3.6), (8.2, 8.0), (5.6, 9.0)]) + solid([(19.8, 20.0), (20.4, 17.4), (16.0, 15.8), (15.0, 18.4)]) + \
        [("fill", heart((16.6, 7.0), 4.6))]


@glyph("walk-dog")
def walk_dog():
    # a paw print
    pad = bez((12.0, 11.4), (15.4, 11.4), (16.4, 14.8), (17.8, 17.0)) + bez((17.8, 17.0), (19.2, 20.8), (15.0, 21.8), (12.0, 20.2))[1:]
    return [("fill", pad + [(24.0 - x, y) for x, y in reversed(pad)]),
            ("fill", oval((8.8, 6.2), 2.2, 3.2, 8)), ("fill", oval((15.2, 6.2), 2.2, 3.2, -8)),
            ("fill", oval((4.2, 11.4), 2.0, 2.8, 22)), ("fill", oval((19.8, 11.4), 2.0, 2.8, -22))]


@glyph("water-plants")
def water_plants():
    # a seedling in a pot
    return solid([(6.4, 15.6), (17.6, 15.6), (16.0, 21.0), (8.0, 21.0)]) + [
        ("line", [(12.0, 15.0), (12.0, 8.6)]), ("fill", leaf((12.2, 10.4), (20.4, 3.8), 0.42)),
        ("fill", leaf((11.8, 8.8), (4.0, 2.8), 0.42))]


# ---- habits to quit -----------------------------------------------------------------------------------

@glyph("no-smoking")
def no_smoking():
    # a lit cigarette, smoke curling up from the tip
    return no([("fill", rect(2.4, 14.0, 17.6, 18.4)), ("fill", rect(19.0, 14.0, 21.6, 18.4)),
               ("cut", [(6.8, 13.0), (6.8, 19.4)], 1.1),
               ("line", bez((20.2, 11.0), (20.6, 7.6), (15.6, 8.8), (15.8, 5.4)) + [(15.8, 3.4)])])


@glyph("no-vaping")
def no_vaping():
    # a vape pen lying flat (mouthpiece left, a button on the body) and a puffy cloud
    return no([("line", [(3.2, 17.4), (6.0, 17.4)])] + solid(rect(8.6, 15.8, 20.6, 19.0)) + [
        ("cutdot", (11.0, 17.4), 1.0),
        ("dot", (13.4, 7.0), 2.2), ("dot", (16.4, 5.2), 3.0), ("dot", (19.6, 7.0), 2.2), ("line", [(13.4, 8.2), (19.6, 8.2)])])


@glyph("no-alcohol")
def no_alcohol():
    # a glass of wine
    bowl = [(6.4, 3.0)] + bez((6.4, 3.0), (4.4, 10.0), (7.4, 14.0), (12.0, 14.0))[1:]
    bowl += [(24.0 - x, y) for x, y in reversed(bowl)][1:]
    wine = [p for p in bowl if p[1] >= 7.0]
    return no(outline(bowl) + [("fill", wine), ("line", [(12.0, 14.0), (12.0, 21.0)]), ("line", [(7.6, 21.0), (16.4, 21.0)])])


@glyph("no-caffeine")
def no_caffeine():
    # a cup of coffee, steaming
    cup = [(4.4, 10.4), (16.4, 10.4)] + bez((16.4, 10.4), (16.4, 17.0), (14.6, 18.0), (12.6, 18.0))[1:] + \
        bez((8.2, 18.0), (6.2, 18.0), (4.4, 17.0), (4.4, 10.4))[:-1]
    return no(solid(cup) + [("arc", (17.0, 13.2), 3.2, -90, 90), ("line", [(4.0, 21.4), (17.0, 21.4)]),
                            ("line", bez((12.6, 7.0), (10.8, 5.6), (14.4, 4.6), (12.6, 2.8)))])


@glyph("no-sugar")
def no_sugar():
    # a wrapped sweet
    c = (12.0, 12.0)
    w1 = [(15.4, 8.6), (17.4, 3.2), (20.8, 6.6)]
    w2 = [(24.0 - x, 24.0 - y) for x, y in w1]
    return no([("dot", c, 5.8)] + solid(w1) + solid(w2))


@glyph("no-soda")
def no_soda():
    # a takeaway cup with a straw
    return no(solid([(6.6, 10.6), (17.4, 10.6), (16.0, 21.0), (8.0, 21.0)]) + [
        ("line", [(4.8, 8.0), (19.2, 8.0)]), ("line", [(13.0, 8.0), (14.4, 3.0), (18.4, 3.0)])])


@glyph("no-junk-food")
def no_junk_food():
    # a burger
    top = [(3.6, 9.8)] + bez((3.6, 9.8), (4.0, 2.6), (20.0, 2.6), (20.4, 9.8))[1:]
    return no(solid(top) + [("line", [(3.2, 13.8), (20.8, 13.8)])] + solid([(4.2, 17.8), (19.8, 17.8), (18.8, 20.4), (5.2, 20.4)]))


@glyph("no-phone")
def no_phone():
    # a phone
    return no(outline(rect(6.4, 3.0, 17.6, 21.0)) + [("line", [(10.8, 17.6), (13.2, 17.6)])])


@glyph("no-social-media")
def no_social_media():
    # a speech bubble with a like
    return no(solid([(3.4, 4.4), (20.6, 4.4), (20.6, 16.0), (10.4, 16.0), (6.2, 20.4), (6.2, 16.0), (3.4, 16.0)]) + [
        ("cutfill", heart((15.6, 8.4), 3.0))])


@glyph("no-tv")
def no_tv():
    # a television with an aerial
    return no(outline(rect(3.2, 8.0, 20.8, 20.6)) + [("line", [(8.4, 3.2), (12.0, 7.6), (15.6, 3.2)])])


@glyph("no-gaming")
def no_gaming():
    # a game controller
    body = [(7.0, 7.4), (17.0, 7.4)] + bez((17.0, 7.4), (20.0, 7.4), (21.0, 12.6), (21.0, 16.6))[1:] + \
        bez((21.0, 16.6), (21.0, 19.2), (18.4, 19.0), (16.0, 15.4))[1:] + [(8.0, 15.4)] + \
        bez((8.0, 15.4), (5.6, 19.0), (3.0, 19.2), (3.0, 16.6))[1:] + bez((3.0, 16.6), (3.0, 12.6), (4.0, 7.4), (7.0, 7.4))[1:-1]
    return no(solid(body) + [("cut", [(6.0, 13.4), (9.0, 13.4)], 1.2), ("cut", [(7.5, 11.9), (7.5, 14.9)], 1.2),
                             ("cutdot", (17.4, 9.8), 1.1), ("cutdot", (18.8, 12.6), 1.1)])


@glyph("no-gambling")
def no_gambling():
    # a die showing five
    return no(solid(rect(4.0, 4.0, 20.0, 20.0)) + [("cutdot", c, 1.7) for c in ((16.4, 7.6), (7.6, 16.4))])


@glyph("no-shopping")
def no_shopping():
    # a shopping bag
    return no(solid([(4.8, 9.2), (19.2, 9.2), (20.2, 20.8), (3.8, 20.8)]) + [
        ("line", [(8.0, 9.0), (8.0, 7.0)] + curve((12.0, 7.0), 4.0, 180, 0)[1:] + [(16.0, 9.0)])])
