"""Phase 21 vehicles. Front faces -Y, tyres touch z = 0.

Wheels are separate roots with the origin on the axle. Anchors use the same
names on every vehicle, so one riding pose can read any of them.
"""

from math import cos, pi, sin, tau

from kit import BRASS, DARK, INK, METAL, MILK, OAK, PAINT, PALE, RED, STEEL, WOOD

LAMP = "FFE9B8"
GLASS = "42606D"
SEAT = "3A4348"
# Helmets follow the stylised head size of the cast, not a real head.
FIT = 1.5


def loft(m, name, sections, color, *, axis="Y", power=2.6, n=28):
    """Skin rounded cross sections [(along, other centre, half width, half depth)]."""
    verts, faces = [], []
    for t, c, hw, hd in sections:
        for i in range(n):
            a = tau * i / n
            x = hw * abs(cos(a)) ** (2 / power) * (1 if cos(a) >= 0 else -1)
            o = c + hd * abs(sin(a)) ** (2 / power) * (1 if sin(a) >= 0 else -1)
            verts.append((x, t, o) if axis == "Y" else (x, o, t))
    flip = axis == "Z"
    for j in range(len(sections) - 1):
        for i in range(n):
            f = (
                j * n + i,
                (j + 1) * n + i,
                (j + 1) * n + (i + 1) % n,
                j * n + (i + 1) % n,
            )
            faces.append(f[::-1] if flip else f)
    first = tuple(range(n))
    last = tuple((len(sections) - 1) * n + i for i in range(n))
    faces += [first[::-1], last] if flip else [first, last[::-1]]
    return m.mesh(name, verts, faces, (0, 0, 0), color)


def fender(m, at, r, w, a0, a1, color, t=0.014):
    """A rounded mudguard around an axle. 0 points to -Y, 90 degrees up."""
    x, y, z = at
    steps = 14
    arc = [a0 + (a1 - a0) * i / steps for i in range(steps + 1)]
    ring = [(y - r * cos(a), z + r * sin(a)) for a in arc]
    inner = [(y - (r - t) * cos(a), z + (r - t) * sin(a)) for a in reversed(arc)]
    return m.prism("Fender", ring + inner, w, color, 0.005, x)


def plate(m, y, z, back=True):
    """An unreadable practice number plate, never a real registration."""
    s = 1 if back else -1
    m.box("Plate", (0, y, z), (0.17, 0.014, 0.12), MILK, 0.005)
    m.box("Plate code", (0, y + s * 0.008, z + 0.025), (0.11, 0.004, 0.022), INK, 0.002)
    m.box("Plate code", (0, y + s * 0.008, z - 0.022), (0.13, 0.004, 0.03), INK, 0.002)


def controls(m, y, z, half=0.31, color=METAL, *, rise=0.03, back=0.07, mirrors=True):
    for s in (-1, 1):
        m.curve(
            "Handlebar",
            [
                (0, y, z),
                (s * half * 0.55, y, z + rise),
                (s * half * 0.8, y + back * 0.7, z + rise),
                (s * half, y + back, z + rise),
            ],
            0.013,
            color,
        )
        m.rod(
            "Grip",
            (s * half * 0.74, y + back * 0.6, z + rise),
            (s * (half + 0.03), y + back * 1.1, z + rise),
            0.021,
            INK,
        )
        m.rod(
            "Lever",
            (s * half * 0.7, y + back * 0.35, z + rise),
            (s * half, y + back * 0.55, z + rise - 0.008),
            0.006,
            STEEL,
        )
        if mirrors:
            m.curve(
                "Mirror stem",
                [
                    (s * half * 0.6, y + 0.01, z + rise),
                    (s * half * 0.75, y - 0.02, z + rise + 0.12),
                    (s * half * 0.95, y - 0.01, z + rise + 0.18),
                ],
                0.0065,
                INK,
            )
            m.ball(
                "Mirror",
                (s * half, y - 0.01, z + rise + 0.2),
                (0.058, 0.016, 0.04),
                INK,
                18,
            )
            m.ball(
                "Mirror glass",
                (s * half, y + 0.004, z + rise + 0.2),
                (0.048, 0.008, 0.031),
                PALE,
                18,
            )
        name = "left" if s > 0 else "right"
        m.anchor("grip_" + name, (s * (half - 0.03), y + back, z + rise))


def axles(m, front, rear):
    m.anchor("axle_front", front)
    m.anchor("axle_rear", rear)


def stand(m, x, y, z):
    m.rod("Kickstand", (x * 0.5, y, z), (x, y + 0.03, 0.012), 0.012, METAL)
    m.ball("Stand foot", (x, y + 0.03, 0.01), (0.022, 0.03, 0.01), INK, 12)
    m.anchor("stand", (x, y + 0.03, 0))


def scooter(m, spec):
    c = PAINT + spec["color"]
    f, r, rad = -0.64, 0.56, 0.235
    m.wheel("Wheel.front", (0, f, rad), rad, 0.1, rim=STEEL)
    m.wheel("Wheel.rear", (0, r, rad), rad, 0.11, rim=STEEL)
    fender(m, (0, f, rad), rad + 0.045, 0.15, 0.25, 2.5, c)
    for s in (-1, 1):
        m.rod("Fork", (s * 0.07, f, rad), (s * 0.055, f + 0.17, 0.66), 0.019, STEEL)
    # Front shield and apron.
    loft(
        m,
        "Front shield",
        [
            (0.3, -0.35, 0.13, 0.05),
            (0.36, -0.38, 0.185, 0.065),
            (0.6, -0.415, 0.205, 0.075),
            (0.82, -0.4, 0.17, 0.075),
            (0.94, -0.37, 0.115, 0.065),
            (0.97, -0.36, 0.07, 0.04),
        ],
        c,
        axis="Z",
    )
    loft(
        m,
        "Inner panel",
        [
            (0.34, -0.33, 0.14, 0.05),
            (0.6, -0.365, 0.16, 0.055),
            (0.82, -0.35, 0.13, 0.055),
            (0.88, -0.34, 0.09, 0.03),
        ],
        MILK,
        axis="Z",
    )
    m.box("Floor", (0, -0.15, 0.315), (0.3, 0.48, 0.065), c, 0.022)
    m.box("Floor mat", (0, -0.17, 0.354), (0.25, 0.34, 0.012), INK, 0.005)
    # Rear body tapers into the tail.
    loft(
        m,
        "Rear body",
        [
            (-0.03, 0.43, 0.1, 0.13),
            (0.02, 0.46, 0.135, 0.18),
            (0.2, 0.49, 0.165, 0.175),
            (0.5, 0.535, 0.165, 0.13),
            (0.74, 0.585, 0.115, 0.08),
            (0.83, 0.61, 0.06, 0.045),
        ],
        c,
    )
    loft(
        m,
        "Lower trim",
        [(0.04, 0.36, 0.11, 0.07), (0.3, 0.38, 0.14, 0.08), (0.6, 0.44, 0.1, 0.06)],
        INK,
    )
    loft(
        m,
        "Seat",
        [
            (0.0, 0.66, 0.08, 0.03),
            (0.06, 0.672, 0.125, 0.045),
            (0.3, 0.668, 0.145, 0.042),
            (0.42, 0.69, 0.15, 0.05),
            (0.68, 0.702, 0.125, 0.045),
            (0.74, 0.7, 0.08, 0.025),
        ],
        SEAT,
    )
    fender(m, (0, r, rad), rad + 0.05, 0.14, 0.9, 2.75, INK)
    # Head, lamp and indicators.
    m.ball("Head", (0, -0.4, 0.985), (0.115, 0.095, 0.075), c, 28)
    m.ball("Head lamp", (0, -0.475, 0.985), (0.068, 0.035, 0.052), LAMP, 22)
    for s in (-1, 1):
        m.ball(
            "Indicator", (s * 0.145, -0.468, 0.76), (0.034, 0.03, 0.022), "F58B3B", 16
        )
    m.box("Emblem", (0, -0.493, 0.64), (0.055, 0.012, 0.03), BRASS, 0.005)
    controls(m, -0.36, 1.005)
    m.ball("Tail lamp", (0, 0.845, 0.61), (0.06, 0.025, 0.03), RED, 18)
    plate(m, 0.83, 0.46)
    m.rod("Plate arm", (0, 0.78, 0.56), (0, 0.825, 0.48), 0.018, INK)
    for s in (-1, 1):
        m.curve(
            "Grab rail",
            [
                (s * 0.15, 0.48, 0.66),
                (s * 0.165, 0.66, 0.69),
                (s * 0.09, 0.84, 0.715),
                (0, 0.86, 0.72),
            ],
            0.012,
            STEEL,
        )
    m.rod("Exhaust", (-0.17, 0.36, 0.24), (-0.18, 0.76, 0.3), 0.046, METAL)
    m.rod("Exhaust tip", (-0.18, 0.74, 0.297), (-0.18, 0.8, 0.306), 0.026, INK)
    m.box("Engine", (0.11, 0.42, 0.25), (0.08, 0.36, 0.13), METAL, 0.03)
    stand(m, 0.2, 0.08, 0.3)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, 0.22, 0.711))
    m.anchor("passenger", (0, 0.54, 0.742))
    m.anchor("foot_left", (0.095, -0.2, 0.36))
    m.anchor("foot_right", (-0.095, -0.2, 0.36))
    m.anchor("helmet", (0, 0.5, 0.74))


def cub(m, spec, *, box=False):
    c = PAINT + spec["color"]
    f, r, rad = -0.62, 0.58, 0.275
    m.wheel("Wheel.front", (0, f, rad), rad, 0.07, spokes=14, rim=STEEL)
    m.wheel("Wheel.rear", (0, r, rad), rad, 0.075, spokes=14, rim=STEEL)
    fender(m, (0, f, rad), rad + 0.035, 0.105, 0.35, 2.55, c)
    fender(m, (0, r, rad), rad + 0.035, 0.12, 0.7, 2.85, c)
    for s in (-1, 1):
        m.curve(
            "Fork",
            [
                (s * 0.065, f, rad),
                (s * 0.06, f + 0.08, 0.5),
                (s * 0.045, f + 0.2, 0.82),
            ],
            0.021,
            c,
        )
        m.rod("Swing arm", (s * 0.07, 0.2, 0.32), (s * 0.07, r, rad), 0.016, METAL)
        m.rod(
            "Shock",
            (s * 0.085, r - 0.01, rad + 0.02),
            (s * 0.085, r - 0.13, 0.6),
            0.02,
            STEEL,
        )
    # The step-through frame dips between shield and seat.
    loft(
        m,
        "Frame",
        [
            (-0.44, 0.7, 0.045, 0.07),
            (-0.32, 0.56, 0.055, 0.075),
            (-0.15, 0.47, 0.06, 0.07),
            (0.04, 0.46, 0.075, 0.08),
            (0.2, 0.52, 0.1, 0.12),
            (0.5, 0.57, 0.1, 0.09),
            (0.72, 0.6, 0.06, 0.05),
        ],
        c,
    )
    for s in (-1, 1):
        loft(
            m,
            "Leg shield",
            [
                (0.3, -0.27, 0.05, 0.012),
                (0.36, -0.3, 0.085, 0.016),
                (0.6, -0.36, 0.1, 0.018),
                (0.78, -0.4, 0.08, 0.016),
                (0.83, -0.41, 0.04, 0.01),
            ],
            MILK,
            axis="Z",
        ).location.x = s * 0.125
    m.box("Engine", (0, -0.02, 0.31), (0.16, 0.25, 0.14), METAL, 0.035)
    m.rod("Cylinder", (0, -0.13, 0.33), (0, -0.28, 0.36), 0.062, STEEL)
    m.rod("Engine cover", (0.07, 0.0, 0.31), (0.105, 0.0, 0.31), 0.07, STEEL)
    m.box("Chain case", (0.085, 0.3, 0.3), (0.025, 0.5, 0.075), c, 0.012)
    m.rod("Exhaust", (-0.12, 0.08, 0.22), (-0.13, 0.8, 0.27), 0.036, STEEL)
    for s in (-1, 1):
        m.rod("Peg", (s * 0.07, -0.02, 0.24), (s * 0.19, -0.02, 0.24), 0.016, INK)
    loft(
        m,
        "Seat",
        [
            (-0.02, 0.665, 0.07, 0.025),
            (0.04, 0.675, 0.11, 0.042),
            (0.3, 0.675, 0.13, 0.042),
            (0.54 if not box else 0.36, 0.68, 0.12, 0.038),
            (0.6 if not box else 0.4, 0.675, 0.07, 0.022),
        ],
        SEAT,
    )
    loft(
        m,
        "Head",
        [
            (-0.55, 0.96, 0.05, 0.05),
            (-0.5, 0.965, 0.085, 0.075),
            (-0.4, 0.95, 0.08, 0.07),
            (-0.34, 0.94, 0.05, 0.04),
        ],
        c,
    )
    m.ball("Head lamp", (0, -0.545, 0.96), (0.062, 0.03, 0.058), LAMP, 22)
    m.ball("Lamp ring", (0, -0.535, 0.96), (0.072, 0.024, 0.068), STEEL, 22)
    for s in (-1, 1):
        m.ball("Indicator", (s * 0.12, -0.46, 0.94), (0.032, 0.03, 0.026), "F58B3B", 16)
    m.rod("Steering", (0, -0.44, 0.74), (0, -0.42, 0.93), 0.05, c)
    controls(m, -0.41, 0.99)
    if box:
        m.box("Rack", (0, 0.66, 0.68), (0.3, 0.42, 0.025), METAL, 0.008)
        m.box("Cargo box", (0, 0.66, 0.9), (0.44, 0.42, 0.4), BRASS, 0.035)
        m.box("Cargo lid", (0, 0.66, 1.09), (0.46, 0.44, 0.05), c, 0.02)
        m.label("GIAO", (0, 0.446, 0.965), 0.1, MILK)
        m.label("HÀNG", (0, 0.446, 0.845), 0.1, MILK)
        for s in (-1, 1):
            m.box(
                "Side stripe", (s * 0.221, 0.66, 0.9), (0.006, 0.3, 0.09), MILK, 0.002
            )
        m.anchor("cargo", (0, 0.66, 0.7))
        m.anchor("helmet", (0, 0.66, 1.115))
    else:
        for s in (-1, 1):
            m.rod(
                "Rack", (s * 0.08, 0.56, 0.665), (s * 0.08, 0.88, 0.665), 0.011, STEEL
            )
        for y in (0.66, 0.76, 0.87):
            m.rod("Rack", (-0.085, y, 0.665), (0.085, y, 0.665), 0.009, STEEL)
        m.anchor("passenger", (0, 0.46, 0.716))
        m.anchor("helmet", (0, 0.46, 0.716))
    m.ball("Tail lamp", (0, 0.9, 0.56), (0.05, 0.03, 0.035), RED, 18)
    plate(m, 0.905, 0.43)
    stand(m, 0.18, 0.1, 0.25)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, 0.18, 0.716))
    m.anchor("foot_left", (0.15, -0.02, 0.256))
    m.anchor("foot_right", (-0.15, -0.02, 0.256))


def ride_hail(m, spec):
    scooter(m, spec)
    m.rod("Phone arm", (0.03, -0.37, 1.02), (0.045, -0.36, 1.1), 0.008, INK)
    o = m.box("Phone", (0.045, -0.35, 1.14), (0.085, 0.014, 0.15), INK, 0.008)
    o.rotation_euler.x = -0.35
    o = m.box("Map", (0.045, -0.3415, 1.141), (0.072, 0.006, 0.13), "9ED8C5", 0.003)
    o.rotation_euler.x = -0.35
    m.ball("Map pin", (0.05, -0.335, 1.15), (0.011, 0.006, 0.011), RED, 10)
    m.anchor("phone", (0.045, -0.34, 1.14))
    with m.sub((0, 0.53, 0.742), pi, FIT * 0.92):
        shell(m, MILK, spec["color"])
    for s in (-1, 1):
        m.box("Livery", (s * 0.163, 0.3, 0.55), (0.014, 0.2, 0.045), MILK, 0.005)


def shell(m, color, band=MILK):
    """Open-face helmet. The origin is the crown support, front faces -Y."""
    dome = [(0, 0.124), (0.012, 0.131), (0.045, 0.135)]
    dome += [
        (0.045 + 0.145 * sin(a), 0.135 * cos(a))
        for a in (pi / 2 * i / 13 for i in range(1, 13))
    ]
    m.lathe("Shell", (0, 0, 0), dome, color, 36)
    m.hoop("Trim", (0, 0, 0.012), 0.128, 0.009, INK)
    o = m.ball("Visor", (0, -0.118, 0.04), (0.105, 0.062, 0.013), INK, 24)
    o.rotation_euler.x = 0.18
    m.hoop("Band", (0, 0, 0.082), 0.1335, 0.006, band)
    m.ball("Lining", (0, 0, 0.012), (0.112, 0.112, 0.01), SEAT, 24)


def helmet(m, spec):
    with m.sub(scale=FIT):
        shell(m, PAINT + spec["color"])
        straps(m)
    m.anchor("head", (0, 0, 0.02))


def straps(m):
    for s in (-1, 1):
        m.curve(
            "Strap",
            [
                (s * 0.118, 0.0, 0.015),
                (s * 0.145, -0.08, 0.008),
                (s * 0.1, -0.17, 0.007),
                (0, -0.196, 0.007),
            ],
            0.006,
            INK,
        )


def frame_rods(m, c, joints, pairs, t=0.016):
    for a, b in pairs:
        m.rod("Frame", joints[a], joints[b], t, c)


def basket(m, y, z, w=0.34, d=0.24, h=0.2, color=STEEL):
    """A wire basket: two rims joined by evenly spaced uprights."""
    for zz, k in ((z, 0.82), (z + h * 0.5, 0.91), (z + h, 1)):
        for s in (-1, 1):
            m.rod(
                "Basket",
                (-w * k / 2, y + s * d * k / 2, zz),
                (w * k / 2, y + s * d * k / 2, zz),
                0.0065,
                color,
            )
            m.rod(
                "Basket",
                (s * w * k / 2, y - d * k / 2, zz),
                (s * w * k / 2, y + d * k / 2, zz),
                0.0065,
                color,
            )
    for i in range(7):
        x = (i / 6 - 0.5) * w
        for s in (-1, 1):
            m.rod(
                "Basket wire",
                (x * 0.82, y + s * d * 0.41, z),
                (x, y + s * d / 2, z + h),
                0.0042,
                color,
            )
        m.rod(
            "Basket floor",
            (x * 0.82, y - d * 0.41, z),
            (x * 0.82, y + d * 0.41, z),
            0.0042,
            color,
        )
    for i in range(1, 5):
        yy = (i / 5 - 0.5) * d
        for s in (-1, 1):
            m.rod(
                "Basket wire",
                (s * w * 0.41, y + yy * 0.82, z),
                (s * w / 2, y + yy, z + h),
                0.0042,
                color,
            )
    m.anchor("basket", (0, y, z + 0.01))


def pedals(m, y, z, reach=0.15):
    m.rod("Crank axle", (-0.075, y, z), (0.075, y, z), 0.016, METAL)
    m.wheel("Chainring", (0.062, y, z), 0.085, 0.012, spokes=5, tyre=METAL, rim=METAL)
    for s, d in ((1, -1), (-1, 1)):
        m.rod(
            "Crank",
            (s * 0.078, y, z),
            (s * 0.085, y + d * reach * 0.94, z + d * 0.02),
            0.01,
            METAL,
        )
        m.box(
            "Pedal",
            (s * 0.13, y + d * reach * 0.94, z + d * 0.02),
            (0.09, 0.065, 0.022),
            INK,
            0.007,
        )
        m.anchor(
            "foot_left" if s > 0 else "foot_right",
            (s * 0.13, y + d * reach * 0.94, z + d * 0.02 + 0.011),
        )


def saddle(m, y, z):
    loft(
        m,
        "Saddle",
        [
            (y - 0.13, z - 0.03, 0.022, 0.018),
            (y - 0.05, z - 0.03, 0.04, 0.027),
            (y + 0.06, z - 0.03, 0.09, 0.03),
            (y + 0.11, z - 0.032, 0.07, 0.022),
        ],
        DARK,
    )


def bicycle(m, spec):
    c = PAINT + spec["color"]
    f, r, rad = -0.54, 0.47, 0.31
    m.wheel("Wheel.front", (0, f, rad), rad, 0.036, spokes=16, rim=STEEL)
    m.wheel("Wheel.rear", (0, r, rad), rad, 0.036, spokes=16, rim=STEEL)
    joints = {
        "crank": (0, 0.03, 0.27),
        "head": (0, -0.38, 0.72),
        "low": (0, -0.4, 0.6),
        "post": (0, 0.16, 0.6),
        "crown": (0, -0.42, 0.64),
    }
    frame_rods(m, c, joints, [("crank", "low"), ("crank", "post")], 0.021)
    m.curve(
        "Top tube",
        [(0, -0.38, 0.7), (0, -0.2, 0.52), (0, 0.0, 0.46), (0, 0.13, 0.52)],
        0.018,
        c,
    )
    m.rod("Head tube", (0, -0.41, 0.58), (0, -0.37, 0.76), 0.024, c)
    for s in (-1, 1):
        m.rod("Fork", (s * 0.03, f, rad), (s * 0.025, -0.42, 0.62), 0.013, c)
        m.rod("Chain stay", (s * 0.03, r, rad), (0, 0.04, 0.27), 0.012, c)
        m.rod("Seat stay", (s * 0.03, r, rad), (0, 0.155, 0.56), 0.011, c)
        m.rod("Rack stay", (s * 0.035, r, rad), (s * 0.06, 0.5, 0.66), 0.007, STEEL)
        m.rod("Rack", (s * 0.06, 0.24, 0.665), (s * 0.06, 0.68, 0.665), 0.009, STEEL)
    for y in (0.3, 0.42, 0.54, 0.67):
        m.rod("Rack", (-0.06, y, 0.665), (0.06, y, 0.665), 0.007, STEEL)
    fender(m, (0, f, rad), rad + 0.02, 0.05, 0.9, 2.7, c, 0.008)
    fender(m, (0, r, rad), rad + 0.02, 0.05, 0.6, 2.7, c, 0.008)
    m.rod("Seat post", (0, 0.15, 0.56), (0, 0.18, 0.68), 0.014, STEEL)
    saddle(m, 0.19, 0.735)
    m.rod("Stem", (0, -0.37, 0.74), (0, -0.36, 0.88), 0.014, STEEL)
    controls(m, -0.35, 0.88, 0.25, STEEL, rise=0.05, back=0.13, mirrors=False)
    basket(m, -0.57, 0.68)
    m.ball("Bell", (0.12, -0.3, 0.965), (0.022, 0.022, 0.018), BRASS, 14)
    m.ball("Lamp", (0, -0.45, 0.6), (0.03, 0.035, 0.03), LAMP, 14)
    m.ball("Reflector", (0, 0.79, 0.42), (0.025, 0.012, 0.025), RED, 12)
    pedals(m, 0.03, 0.27)
    stand(m, 0.15, 0.36, 0.28)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, 0.19, 0.735))
    m.anchor("passenger", (0, 0.46, 0.675))
    m.anchor("helmet", (0, -0.57, 0.7))


def ebike(m, spec):
    c = PAINT + spec["color"]
    f, r, rad = -0.55, 0.48, 0.225
    m.wheel("Wheel.front", (0, f, rad), rad, 0.075, rim=STEEL)
    m.wheel("Wheel.rear", (0, r, rad), rad, 0.08, rim=STEEL)
    fender(m, (0, f, rad), rad + 0.035, 0.1, 0.5, 2.6, c)
    fender(m, (0, r, rad), rad + 0.035, 0.1, 0.6, 2.7, c)
    for s in (-1, 1):
        m.rod("Fork", (s * 0.055, f, rad), (s * 0.045, f + 0.14, 0.62), 0.016, STEEL)
    loft(
        m,
        "Front shield",
        [
            (0.34, -0.34, 0.09, 0.03),
            (0.42, -0.36, 0.125, 0.04),
            (0.62, -0.39, 0.12, 0.05),
            (0.8, -0.385, 0.075, 0.045),
            (0.86, -0.38, 0.045, 0.03),
        ],
        c,
        axis="Z",
    )
    loft(
        m,
        "Frame",
        [
            (-0.34, 0.4, 0.05, 0.055),
            (-0.2, 0.3, 0.06, 0.045),
            (0.04, 0.285, 0.07, 0.045),
            (0.14, 0.34, 0.075, 0.07),
            (0.26, 0.42, 0.06, 0.055),
            (0.5, 0.49, 0.04, 0.03),
        ],
        c,
    )
    m.box("Battery", (0, 0.1, 0.44), (0.12, 0.18, 0.24), INK, 0.03)
    m.box("Charge light", (0.062, 0.1, 0.5), (0.006, 0.035, 0.05), "9CCB57", 0.002)
    m.box("Foot board", (0, -0.14, 0.33), (0.22, 0.28, 0.025), INK, 0.01)
    m.rod("Seat post", (0, 0.17, 0.5), (0, 0.19, 0.63), 0.022, STEEL)
    loft(
        m,
        "Seat",
        [
            (0.02, 0.655, 0.04, 0.02),
            (0.08, 0.66, 0.08, 0.034),
            (0.24, 0.66, 0.115, 0.038),
            (0.32, 0.66, 0.08, 0.025),
        ],
        SEAT,
    )
    m.box("Rear cushion", (0, 0.5, 0.57), (0.17, 0.28, 0.055), SEAT, 0.022)
    for s in (-1, 1):
        m.rod(
            "Cushion stay", (s * 0.055, 0.49, 0.25), (s * 0.06, 0.5, 0.55), 0.011, STEEL
        )
    m.rod("Stem", (0, -0.38, 0.84), (0, -0.36, 0.95), 0.022, STEEL)
    m.ball("Head lamp", (0, -0.445, 0.79), (0.045, 0.03, 0.045), LAMP, 18)
    controls(m, -0.35, 0.94, 0.27)
    m.box("Display", (0, -0.35, 0.985), (0.09, 0.05, 0.035), INK, 0.01)
    basket(m, -0.6, 0.67, 0.3, 0.21, 0.18, INK)
    pedals(m, -0.02, 0.24, 0.11)
    m.ball("Tail lamp", (0, 0.735, 0.44), (0.035, 0.018, 0.022), RED, 14)
    stand(m, 0.15, 0.3, 0.26)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, 0.2, 0.697))
    m.anchor("passenger", (0, 0.5, 0.597))
    m.anchor("helmet", (0, -0.6, 0.69))


def cyclo(m, spec):
    c = PAINT + spec["color"]
    f, r, rad = -0.36, 0.82, 0.3
    for s, name in ((1, "left"), (-1, "right")):
        m.wheel("Wheel." + name, (s * 0.47, f, rad), rad, 0.045, spokes=16, rim=STEEL)
        fender(m, (s * 0.47, f, rad), rad + 0.03, 0.07, 0.5, 2.6, c, 0.01)
    m.rod("Front axle", (-0.47, f, rad), (0.47, f, rad), 0.018, METAL)
    m.wheel("Wheel.rear", (0, r, rad), rad, 0.045, spokes=16, rim=STEEL)
    fender(m, (0, r, rad), rad + 0.03, 0.07, 0.6, 2.7, c, 0.01)
    # Passenger tub, upholstered bench and a folding hood.
    m.prism(
        "Tub",
        [
            (-0.78, 0.24),
            (-0.74, 0.31),
            (-0.34, 0.36),
            (-0.27, 0.46),
            (0.06, 0.46),
            (0.16, 0.98),
            (0.22, 0.98),
            (0.12, 0.36),
            (-0.3, 0.26),
        ],
        0.72,
        c,
        0.018,
    )
    m.box("Cushion", (0, -0.1, 0.49), (0.64, 0.38, 0.09), BRASS, 0.035)
    o = m.box("Back cushion", (0, 0.095, 0.75), (0.64, 0.08, 0.44), BRASS, 0.035)
    o.rotation_euler.x = -0.19
    for s in (-1, 1):
        m.curve(
            "Arm rest",
            [
                (s * 0.36, 0.13, 0.78),
                (s * 0.37, -0.1, 0.74),
                (s * 0.37, -0.28, 0.7),
                (s * 0.36, -0.3, 0.42),
            ],
            0.019,
            STEEL,
        )
        m.rod("Push bar", (s * 0.3, 0.19, 0.93), (s * 0.3, 0.28, 0.98), 0.016, STEEL)
    m.rod("Steering bar", (-0.34, 0.28, 0.98), (0.34, 0.28, 0.98), 0.019, INK)
    ribs = [(0.28, 1.0), (0.3, 1.28), (0.16, 1.5), (-0.12, 1.58), (-0.42, 1.5)]
    hood = ribs + [(y * 0.94 + 0.01, z - 0.022) for y, z in reversed(ribs)]
    m.prism("Hood", hood, 0.78, MILK, 0.006)
    for y, z in ribs[1:]:
        m.rod("Hood rib", (-0.4, y, z), (0.4, y, z), 0.011, c)
        for s in (-1, 1):
            m.rod(
                "Hood strut", (s * 0.385, 0.15, 0.92), (s * 0.395, y, z), 0.008, STEEL
            )
    # Driver behind the passenger.
    m.curve(
        "Spine",
        [(0, 0.0, 0.3), (0, 0.3, 0.3), (0, 0.5, 0.42), (0, 0.6, 0.74)],
        0.024,
        c,
    )
    for s in (-1, 1):
        m.rod("Stay", (s * 0.04, r, rad), (0, 0.57, 0.62), 0.013, c)
        m.rod("Stay", (s * 0.04, r, rad), (0, 0.42, 0.34), 0.013, c)
    saddle(m, 0.62, 0.82)
    m.rod("Seat post", (0, 0.6, 0.7), (0, 0.62, 0.78), 0.015, STEEL)
    pedals(m, 0.42, 0.33)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, 0.62, 0.82))
    m.anchor("passenger", (0, -0.1, 0.535))
    m.anchor("grip_left", (0.28, 0.28, 0.99))
    m.anchor("grip_right", (-0.28, 0.28, 0.99))


def car_wheels(m, x, ys, rad, w):
    for name, y in zip(("front", "rear"), ys):
        for s, side in ((1, "left"), (-1, "right")):
            m.cyl(
                "Arch", (0, 0, 0), rad + 0.06, 0.07, INK, 0.012, 40
            ).matrix_basis = arch_matrix(s * (x - 0.012), y, rad)
            m.wheel(f"Wheel.{name}_{side}", (s * (x - 0.03), y, rad), rad, w, rim=PALE)


def arch_matrix(x, y, z):
    from mathutils import Matrix

    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(pi / 2, 4, "Y")


def taxi(m, spec):
    c = PAINT + spec["color"]
    rad = 0.3
    half = 0.8
    loft(
        m,
        "Body",
        [
            (-1.9, 0.5, 0.6, 0.14),
            (-1.84, 0.52, 0.72, 0.22),
            (-1.6, 0.55, half, 0.29),
            (-0.9, 0.585, half, 0.325),
            (0.9, 0.595, half, 0.335),
            (1.62, 0.59, half, 0.325),
            (1.82, 0.57, 0.73, 0.26),
            (1.88, 0.55, 0.62, 0.17),
        ],
        c,
        power=5,
        n=40,
    )
    m.box("Sill", (0, 0, 0.27), (1.5, 2.9, 0.1), INK, 0.03)
    # Greenhouse: dark glazing held by painted pillars.
    a, b = (0, 0.28, 1.36), (0, 0.14, 0.9)
    sa, sb = (1.2, 1.28), (1.46, 2.36)
    m.taper("Glazing", a, b, sa, sb, GLASS, 0.06)
    m.box("Roof", (0, 0.28, 1.375), (1.24, 1.36, 0.075), c, 0.034)
    for s in (-1, 1):
        for y0, y1 in (
            (b[1] - sb[1] / 2, a[1] - sa[1] / 2),
            (b[1] + sb[1] / 2, a[1] + sa[1] / 2),
            (0.22, 0.27),
        ):
            m.rod(
                "Pillar",
                (s * (sb[0] / 2 - 0.018), y0, 0.9),
                (s * (sa[0] / 2 - 0.008), y1, 1.36),
                0.032,
                c,
            )
        m.rod("Belt", (s * 0.745, -1.0, 0.915), (s * 0.745, 1.3, 0.915), 0.022, STEEL)
        m.box("Stripe", (s * 0.799, 0, 0.66), (0.012, 2.0, 0.13), MILK, 0.005)
        for i in range(8):
            m.box(
                "Checker",
                (s * 0.805, -0.86 + i * 0.245, 0.66 + 0.033 * (-1) ** i),
                (0.012, 0.12, 0.062),
                INK,
                0.002,
            )
        for y in (-0.62, 0.22, 1.02):
            m.box("Door seam", (s * 0.8, y, 0.66), (0.012, 0.012, 0.46), INK, 0.002)
        for y in (0.05, 0.84):
            m.box("Door handle", (s * 0.812, y, 0.8), (0.022, 0.15, 0.03), STEEL, 0.008)
        m.ball("Mirror", (s * 0.86, -0.72, 0.97), (0.085, 0.05, 0.06), c, 20)
        m.ball("Head lamp", (s * 0.56, -1.845, 0.6), (0.14, 0.05, 0.075), LAMP, 24)
        m.ball("Indicator", (s * 0.71, -1.78, 0.58), (0.05, 0.06, 0.05), "F58B3B", 16)
        m.ball("Tail lamp", (s * 0.6, 1.85, 0.66), (0.11, 0.04, 0.085), RED, 22)
    m.box("Grille", (0, -1.89, 0.46), (0.62, 0.04, 0.11), INK, 0.018)
    for y in (-1.9, 1.89):
        m.box("Bumper", (0, y, 0.34), (1.34, 0.1, 0.1), INK, 0.04)
    for s, y in ((-1, -1.955), (1, 1.95)):
        m.box("Plate", (0, y, 0.35), (0.34, 0.014, 0.09), MILK, 0.005)
        m.box("Plate code", (0, y + s * 0.008, 0.35), (0.26, 0.004, 0.035), INK, 0.002)
    m.box("Roof sign base", (0, 0.15, 1.43), (0.5, 0.17, 0.04), INK, 0.012)
    m.box("Roof sign", (0, 0.15, 1.52), (0.46, 0.13, 0.15), MILK, 0.03)
    m.label("TAXI", (0, 0.082, 1.52), 0.115, RED)
    car_wheels(m, 0.79, (-1.2, 1.18), rad, 0.17)
    axles(m, (0, -1.2, rad), (0, 1.18, rad))
    m.anchor("door_driver", (0.85, -0.2, 0))
    m.anchor("door_passenger", (-0.85, 0.6, 0))
    m.anchor("seat", (0.36, -0.1, 0.56))


def bus(m, spec):
    c = PAINT + spec["color"]
    long, half, rad = 6.4, 1.08, 0.4
    f = -long / 2
    m.box("Lower body", (0, 0, 0.77), (half * 2, long, 0.94), c, 0.11)
    m.box("Skirt", (0, 0, 0.34), (half * 2 - 0.1, long - 0.14, 0.14), INK, 0.03)
    m.box("Glazing", (0, 0, 1.72), (half * 2 - 0.03, long - 0.03, 1.0), GLASS, 0.09)
    m.box("Roof", (0, 0, 2.42), (half * 2, long, 0.42), MILK, 0.13)
    m.box("Roof band", (0, 0, 2.235), (half * 2 + 0.006, long + 0.006, 0.09), c, 0.03)
    for s in (-1, 1):
        m.box(
            "Waist",
            (s * (half + 0.002), 0, 1.09),
            (0.014, long - 0.24, 0.1),
            MILK,
            0.005,
        )
        doors = (-2.35, 0.62) if s < 0 else ()
        for i in range(8):
            y = f + 0.5 + i * 0.785
            if any(abs(y - d) < 0.3 for d in doors):
                continue
            m.box("Pillar", (s * (half - 0.006), y, 1.72), (0.04, 0.075, 1.0), c, 0.012)
        for d in doors:
            m.box(
                "Door frame",
                (s * (half - 0.004), d, 1.28),
                (0.05, 0.98, 1.92),
                MILK,
                0.02,
            )
            for k in (-1, 1):
                m.box(
                    "Door glass",
                    (s * (half + 0.018), d + k * 0.225, 1.34),
                    (0.02, 0.38, 1.62),
                    GLASS,
                    0.03,
                )
            m.rod(
                "Door rail",
                (s * (half + 0.035), d, 0.72),
                (s * (half + 0.035), d, 1.9),
                0.011,
                BRASS,
            )
        for y in (f, -f):
            m.box(
                "Corner post",
                (s * (half - 0.05), y * 0.985, 1.72),
                (0.11, 0.12, 1.02),
                c,
                0.035,
            )
        m.ball("Head lamp", (s * 0.78, f - 0.005, 0.72), (0.15, 0.045, 0.1), LAMP, 24)
        m.ball(
            "Indicator", (s * 0.98, f + 0.02, 0.72), (0.06, 0.05, 0.07), "F58B3B", 16
        )
        m.box("Tail lamp", (s * 0.9, -f + 0.002, 0.82), (0.13, 0.03, 0.28), RED, 0.012)
        m.curve(
            "Mirror arm",
            [
                (s * 1.0, f + 0.02, 2.2),
                (s * 1.16, f - 0.18, 2.2),
                (s * 1.18, f - 0.2, 1.98),
            ],
            0.018,
            INK,
        )
        m.box("Mirror", (s * 1.18, f - 0.2, 1.84), (0.15, 0.06, 0.28), INK, 0.025)
        m.rod(
            "Wiper", (s * 0.1, f - 0.008, 1.26), (s * 0.55, f - 0.008, 1.62), 0.01, INK
        )
    m.box("Bumper", (0, f - 0.02, 0.42), (2.02, 0.12, 0.17), INK, 0.05)
    m.box("Rear bumper", (0, -f + 0.02, 0.42), (2.02, 0.12, 0.17), INK, 0.05)
    m.box("Grille", (0, f - 0.004, 0.72), (0.8, 0.02, 0.12), INK, 0.008)
    m.box("Route sign", (0, f - 0.006, 2.42), (1.4, 0.05, 0.25), INK, 0.018)
    m.label("19 · CHỢ", (0, f - 0.036, 2.42), 0.18, "F7C745")
    m.box("Side sign", (-half - 0.008, -1.35, 2.42), (0.03, 0.9, 0.2), INK, 0.01)
    with m.sub((-half - 0.026, -1.35, 2.42), -pi / 2):
        m.label("XE BUÝT", (0, 0, 0), 0.15, "F7C745")
    m.box("Vent", (0, 0.5, 2.67), (1.1, 1.5, 0.12), PALE, 0.045)
    m.box("Plate", (0, f - 0.088, 0.42), (0.36, 0.014, 0.1), MILK, 0.005)
    m.box("Plate", (0, -f + 0.088, 0.42), (0.36, 0.014, 0.1), MILK, 0.005)
    car_wheels(m, half, (-2.35 + 0.98, 2.0), rad, 0.24)
    axles(m, (0, -1.37, rad), (0, 2.0, rad))
    m.anchor("door_front", (-half - 0.05, -2.35, 0))
    m.anchor("door_rear", (-half - 0.05, 0.62, 0))
    m.anchor("seat", (0.6, -2.5, 1.0))


def crate(m, x, y, z, w, d, h, color, fill=None):
    for zz in (0.14, 0.5, 0.86):
        for s in (-1, 1):
            m.box(
                "Crate slat",
                (x, y + s * (d / 2 - 0.01), z + h * zz),
                (w, 0.018, h * 0.25),
                color,
                0.005,
            )
            m.box(
                "Crate slat",
                (x + s * (w / 2 - 0.01), y, z + h * zz),
                (0.018, d - 0.02, h * 0.25),
                color,
                0.005,
            )
    m.box("Crate base", (x, y, z + 0.012), (w - 0.02, d - 0.02, 0.02), color, 0.004)
    if fill:
        for i in range(12):
            m.ball(
                "Fruit",
                (
                    x + ((i % 4) - 1.5) * w * 0.21,
                    y + ((i // 4) - 1) * d * 0.27,
                    z + h * 0.84,
                ),
                (w * 0.115, w * 0.115, w * 0.105),
                fill,
                12,
            )


def truck(m, spec):
    c = PAINT + spec["color"]
    rad = 0.29
    half = 0.79
    m.box("Chassis", (0, 0.35, 0.4), (1.1, 3.5, 0.14), INK, 0.03)
    # Flat-nosed cab.
    m.prism(
        "Cab",
        [(-1.96, 0.36), (-2.0, 0.62), (-1.94, 1.02), (-0.72, 1.06), (-0.7, 0.36)],
        half * 2,
        c,
        0.075,
    )
    m.taper(
        "Glazing",
        (0, -1.24, 1.66),
        (0, -1.33, 1.02),
        (1.32, 0.98),
        (1.5, 1.2),
        GLASS,
        0.05,
    )
    m.box("Roof", (0, -1.22, 1.68), (1.36, 1.06, 0.09), c, 0.04)
    m.box("Back panel", (0, -0.77, 1.35), (1.42, 0.07, 0.68), c, 0.03)
    for s in (-1, 1):
        m.rod("Pillar", (s * 0.735, -1.92, 1.02), (s * 0.65, -1.72, 1.66), 0.034, c)
        m.box(
            "Door seam",
            (s * (half + 0.001), -1.66, 0.84),
            (0.01, 0.012, 0.36),
            INK,
            0.002,
        )
        m.box(
            "Door handle",
            (s * (half + 0.01), -0.92, 0.92),
            (0.02, 0.13, 0.03),
            STEEL,
            0.008,
        )
        m.ball("Head lamp", (s * 0.56, -1.99, 0.72), (0.12, 0.04, 0.075), LAMP, 22)
        m.ball(
            "Indicator", (s * 0.72, -1.97, 0.72), (0.045, 0.045, 0.055), "F58B3B", 16
        )
        m.curve(
            "Mirror arm",
            [(s * 0.72, -1.86, 1.2), (s * 0.87, -1.92, 1.24), (s * 0.9, -1.92, 1.3)],
            0.013,
            INK,
        )
        m.box("Mirror", (s * 0.9, -1.92, 1.38), (0.1, 0.04, 0.17), INK, 0.018)
    m.box("Bumper", (0, -2.01, 0.42), (1.5, 0.1, 0.14), PALE, 0.04)
    m.box("Plate", (0, -2.065, 0.43), (0.32, 0.014, 0.09), MILK, 0.005)
    m.box("Grille", (0, -1.995, 0.72), (0.66, 0.03, 0.08), INK, 0.01)
    # Cargo bed with drop sides.
    m.box("Bed", (0, 0.78, 0.58), (1.62, 2.86, 0.08), WOOD, 0.014)
    for s in (-1, 1):
        for zz in (0.72, 0.9):
            m.box("Side board", (s * 0.8, 0.78, zz), (0.035, 2.86, 0.15), c, 0.012)
        for y in (-0.6, 0.3, 1.2, 2.16):
            m.box("Bed post", (s * 0.825, y, 0.79), (0.035, 0.07, 0.42), STEEL, 0.01)
    for y in (-0.63, 2.19):
        for zz in (0.72, 0.9):
            m.box("End board", (0, y, zz), (1.6, 0.035, 0.15), c, 0.012)
    fills = ("F58B3B", "5FA55A", "F2C14E", "DC4836")
    for i in range(6):
        crate(
            m,
            -0.37 + 0.74 * (i % 2),
            -0.24 + (i // 2) * 0.74,
            0.62,
            0.66,
            0.62,
            0.34,
            (OAK, "79B9DB")[(i // 2) % 2],
            fills[(i * 3) % 4],
        )
    for i in range(3):
        m.ball(
            "Sack",
            (-0.45 + i * 0.45, 1.9, 0.8),
            (0.24, 0.2, 0.19),
            ("E8D2A6", MILK)[i % 2],
            20,
        )
    for s in (-1, 1):
        m.box("Tail lamp", (s * 0.66, 2.22, 0.52), (0.16, 0.03, 0.08), RED, 0.01)
    car_wheels(m, 0.77, (-1.36, 1.3), rad, 0.17)
    axles(m, (0, -1.36, rad), (0, 1.3, rad))
    m.anchor("cargo", (0, 0.78, 0.62))
    m.anchor("seat", (0.36, -1.1, 0.72))


def ba_gac(m, spec):
    c = PAINT + spec["color"]
    f, r, rad = -1.2, 0.72, 0.27
    m.wheel("Wheel.front", (0, f, rad), rad, 0.085, spokes=12, rim=STEEL)
    fender(m, (0, f, rad), rad + 0.04, 0.12, 0.4, 2.5, c)
    for s, side in ((1, "left"), (-1, "right")):
        m.rod("Fork", (s * 0.06, f, rad), (s * 0.05, f + 0.2, 0.84), 0.02, STEEL)
        m.wheel("Wheel." + side, (s * 0.58, r, rad), rad, 0.1, rim=PALE)
    m.rod("Rear axle", (-0.58, r, rad), (0.58, r, rad), 0.028, INK)
    loft(
        m,
        "Tank",
        [
            (-0.98, 0.66, 0.05, 0.05),
            (-0.9, 0.68, 0.11, 0.09),
            (-0.66, 0.66, 0.12, 0.1),
            (-0.52, 0.62, 0.08, 0.07),
        ],
        c,
    )
    m.box("Engine", (0, -0.78, 0.38), (0.24, 0.34, 0.26), METAL, 0.045)
    for i in range(4):
        m.box("Fin", (0, -0.86, 0.4 + i * 0.035), (0.27, 0.16, 0.012), STEEL, 0.004)
    m.rod("Frame", (0, -1.0, 0.68), (0, -0.55, 0.3), 0.025, INK)
    for s in (-1, 1):
        m.box("Frame rail", (s * 0.3, 0.2, 0.42), (0.06, 1.7, 0.07), INK, 0.015)
        m.rod("Frame arm", (0, -0.62, 0.42), (s * 0.3, -0.5, 0.42), 0.025, INK)
        m.rod("Peg", (s * 0.1, -0.8, 0.29), (s * 0.24, -0.8, 0.29), 0.017, INK)
    loft(
        m,
        "Seat",
        [
            (-0.56, 0.655, 0.07, 0.025),
            (-0.5, 0.665, 0.125, 0.04),
            (-0.2, 0.67, 0.15, 0.042),
            (-0.14, 0.665, 0.1, 0.025),
        ],
        SEAT,
    )
    m.box("Seat box", (0, -0.35, 0.53), (0.26, 0.36, 0.2), c, 0.03)
    m.ball("Head lamp", (0, -1.08, 0.86), (0.075, 0.06, 0.075), LAMP, 20)
    m.ball("Lamp bowl", (0, -1.05, 0.86), (0.085, 0.07, 0.085), c, 20)
    controls(m, -0.97, 0.93, 0.32)
    m.box("Bed", (0, 0.66, 0.5), (1.12, 1.5, 0.06), WOOD, 0.012)
    for s in (-1, 1):
        for zz in (0.62, 0.78):
            m.box("Side board", (s * 0.56, 0.66, zz), (0.03, 1.5, 0.12), c, 0.01)
        for y in (-0.06, 0.66, 1.38):
            m.box("Bed post", (s * 0.585, y, 0.68), (0.03, 0.05, 0.36), STEEL, 0.008)
        fender(m, (s * 0.64, r, rad), rad + 0.06, 0.15, 0.5, 2.64, INK, 0.012)
    for y in (-0.09, 1.41):
        for zz in (0.62, 0.78):
            m.box("End board", (0, y, zz), (1.12, 0.03, 0.12), c, 0.01)
    for i in range(3):
        m.ball(
            "Sack",
            (-0.3 + i * 0.3, 0.2, 0.69),
            (0.19, 0.22, 0.17),
            (MILK, "E8D2A6")[i % 2],
            20,
        )
    for i in range(2):
        m.box(
            "Carton",
            (-0.25 + i * 0.5, 0.95, 0.7),
            (0.44, 0.56, 0.34),
            (OAK, "C98449")[i],
            0.018,
        )
        m.box("Tape", (-0.25 + i * 0.5, 0.95, 0.871), (0.06, 0.565, 0.006), MILK, 0.002)
    axles(m, (0, f, rad), (0, r, rad))
    m.anchor("seat", (0, -0.34, 0.71))
    m.anchor("foot_left", (0.19, -0.8, 0.307))
    m.anchor("foot_right", (-0.19, -0.8, 0.307))
    m.anchor("cargo", (0, 0.66, 0.53))


MAKE = {
    "scooter": scooter,
    "cub": cub,
    "cub_delivery": lambda m, spec: cub(m, spec, box=True),
    "ride_hail": ride_hail,
    "bicycle": bicycle,
    "ebike": ebike,
    "cyclo": cyclo,
    "taxi": taxi,
    "bus": bus,
    "truck": truck,
    "ba_gac": ba_gac,
    "helmet": helmet,
    "helmet_green": helmet,
}
