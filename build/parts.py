"""The parts kit: one figure and one of each piece of equipment.

Every glyph is drawn from these parts and nothing else, so the family stays
consistent. Coordinates are in the 24 x 24 grid, y pointing down. Angles are
in degrees, counter-clockwise, 0 = right, 90 = up, -90 = down.

A drawing is a list of elements:
    ("line", [(x, y), ...])   a 2-unit round-capped, round-joined stroke
    ("dot", (x, y), r)        a filled circle
    ("ring", (x, y), r)       a stroked circle (2-unit stroke)
    ("arc", (x, y), r, a0, a1) a stroked arc from angle a0 to a1
"""
from math import cos, sin, radians

STROKE = 2.0

# Figure proportions: fixed for every icon. Only the pose changes.
HEAD_R = 1.8      # head diameter 3.6 ("about 4")
NECK = 2.6        # shoulder point to head centre
TORSO = 4.4       # hip to shoulder
UPPER_ARM = 3.4
FOREARM = 3.3
SHOULDER = 1.6   # front view only: half the shoulder width
THIGH = 3.4
SHIN = 3.4

FLOOR = 21.0      # centre line of the floor / mat, and where standing feet land


def ik(a, c, l1, l2, bend=1):
    """Two-bone inverse kinematics: the middle joint between a and c.
    bend=+1 puts the joint to the left of the a->c direction, -1 to the right.
    If c is out of reach the limb straightens towards it."""
    from math import atan2, acos, degrees, hypot
    dx, dy = c[0] - a[0], -(c[1] - a[1])
    d = hypot(dx, dy)
    base = degrees(atan2(dy, dx))
    if d >= l1 + l2 - 1e-6:
        return step(a, base, l1)
    cosang = (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d)
    off = degrees(acos(max(-1.0, min(1.0, cosang))))
    return step(a, base + bend * off, l1)


def step(p, angle, length):
    a = radians(angle)
    return (p[0] + cos(a) * length, p[1] - sin(a) * length)


def figure(hip, torso=90, arms=((-90, -90), (-90, -90)), legs=((-90, -90), (-90, -90)),
           head=None, bend=None, front=False):
    """A person. `torso` is the direction from hip to shoulder. `arms` and `legs`
    are (upper, lower) absolute directions for the near and far limb (pass None
    to hide one). `head` tilts the neck away from the torso line. `bend` curves
    the spine: the upper half of the torso takes this direction instead.

    Returns (elements, joints).
    """
    if bend is None:
        shoulder = step(hip, torso, TORSO)
        spine = [hip, shoulder]
        neck_dir = torso
    else:
        mid = step(hip, torso, TORSO / 2)
        shoulder = step(mid, bend, TORSO / 2)
        spine = [hip, mid, shoulder]
        neck_dir = bend
    head_c = step(shoulder, neck_dir if head is None else head, NECK)
    els = [("line", spine), ("dot", head_c, HEAD_R)]
    joints = {"hip": hip, "shoulder": shoulder, "head": head_c, "hands": [], "feet": [],
              "elbows": [], "knees": []}
    roots = [shoulder, shoulder]
    if front:
        roots = [step(shoulder, neck_dir + 90, SHOULDER), step(shoulder, neck_dir - 90, SHOULDER)]
        els.append(("line", roots))
    for root, limb in zip(roots, arms or ()):
        if limb is None:
            continue
        e, h = _limb(root, limb, UPPER_ARM, FOREARM)
        els.append(("line", [root, e, h]))
        joints["elbows"].append(e)
        joints["hands"].append(h)
    for limb in legs:
        if limb is None:
            continue
        k, f = _limb(hip, limb, THIGH, SHIN)
        els.append(("line", [hip, k, f]))
        joints["knees"].append(k)
        joints["feet"].append(f)
    return els, joints


def _limb(root, spec, l1, l2):
    """spec is (upper_angle, lower_angle) or ("to", (x, y), bend) for IK."""
    if spec[0] == "to":
        target = spec[1]
        bend = spec[2] if len(spec) > 2 else 1
        mid = ik(root, target, l1, l2, bend)
        from math import atan2, degrees
        ang = degrees(atan2(-(target[1] - mid[1]), target[0] - mid[0]))
        return mid, step(mid, ang, l2)
    m = step(root, spec[0], l1)
    return m, step(m, spec[1], l2)


def standing_hip(x, legs_down=True):
    """Hip position for a figure standing straight with feet on the floor."""
    return (x, FLOOR - THIGH - SHIN)


# ---- equipment -------------------------------------------------------------

PLATE_R = 2.4    # ring centre line; outer radius 3.4, hole radius 1.4


def plate_side(c):
    """Barbell seen from the side: the near plate (a ring, so it never reads as
    a head) covers the far one; the bar runs through its hole."""
    return [("ring", c, PLATE_R)]


BAR_HALF = 5.6
PLATE_H = 4.0


def barbell(c, half=BAR_HALF, plate_h=PLATE_H):
    """The barbell: a bar and two plates, always drawn this way (the bar runs
    across the picture even in side views, the convention that reads best)."""
    x, y = c
    return [
        ("line", [(x - half, y), (x + half, y)]),
        ("line", [(x - half + 1, y - plate_h / 2), (x - half + 1, y + plate_h / 2)]),
        ("line", [(x + half - 1, y - plate_h / 2), (x + half - 1, y + plate_h / 2)]),
    ]


def dumbbell(c, angle=0, half=1.6, bell=1.8):
    """A dumbbell: short handle, a bell at each end, centred on the hand."""
    a = step(c, angle, half)
    b = step(c, angle + 180, half)
    out = [("line", [a, b])]
    for end in (a, b):
        out.append(("line", [step(end, angle + 90, bell), step(end, angle - 90, bell)]))
    return out


def kettlebell(handle, up=False):
    """A kettlebell held at `handle` (the hand), bell below; up=True puts the
    bell above the hand (pressed overhead)."""
    x, y = handle
    if up:
        return [("arc", (x, y - 2.4), 2.4, 180, 360), ("dot", (x, y - 4.4), 2.7)]
    return [("arc", (x, y + 2.4), 2.4, 0, 180), ("dot", (x, y + 4.4), 2.7)]


def chevron(c, angle, size=1.7):
    """A motion mark: a small V pointing in `angle` (shrug up, squeeze in...)."""
    tip = step(c, angle, size * 0.5)
    return [("line", [step(tip, angle + 135, size), tip, step(tip, angle - 135, size)])]


def box(x0, x1, top):
    """A plyo box / step: top edge and two sides down to the floor."""
    return [("line", [(x0, FLOOR), (x0, top), (x1, top), (x1, FLOOR)])]


def roller(c):
    """A machine pad seen end-on (leg extension / curl roller)."""
    return [("dot", c, 1.5)]


def bench(x0, x1, y, legs=None):
    """A flat bench pad from x0 to x1 at height y, with legs to the floor."""
    legs = legs if legs is not None else (x0 + 1.5, x1 - 1.5)
    out = [("line", [(x0, y), (x1, y)])]
    for lx in legs:
        out.append(("line", [(lx, y), (lx, FLOOR)]))
    return out


def incline_bench(p0, p1, legs):
    out = [("line", [p0, p1])]
    for top in legs:
        out.append(("line", [top, (top[0], FLOOR)]))
    return out


def mat(x0=3.0, x1=21.0, y=FLOOR):
    return [("line", [(x0, y), (x1, y)])]


def bar(x0, x1, y):
    """A fixed bar (pull-up bar, parallel bars)."""
    return [("line", [(x0, y), (x1, y)])]


def cable(top, handle):
    """A cable stack: pulley at `top`, line down to a handle at `handle`."""
    return [("dot", top, 1.5), ("line", [top, handle])]


def machine(x0, y0, x1, y1):
    """A simple machine frame: an upright and a top beam."""
    return [("line", [(x0, FLOOR), (x0, y0), (x1, y0)])]


def wheel(c, r=3.6):
    return [("ring", c, r)]
