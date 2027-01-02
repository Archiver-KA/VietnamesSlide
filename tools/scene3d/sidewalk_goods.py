"""Street food, drinks and utensils. Small objects stay chunky at lesson scale."""

from math import cos, pi, sin, tau

from kit import BRASS, DARK, INK, JADE, METAL, MILK, OAK, PALE, RED, STEEL, TEAL, WOOD

COFFEE = "5B3423"
MILKY = "F4DDB4"
CRUST = "DB9346"
LEAF = "4E9E54"
LIME = "A3CB54"
CANE = "B9973F"


def place(fn):
    """Adapt a maker that needs no source record."""
    return lambda m, spec: fn(m)


def tumbler(m, r, h, fill, *, top=None, ice=True):
    m.lathe(
        "Glass",
        (0, 0, 0),
        [(0, r * 0.82), (0.008, r * 0.86), (h, r), (h, r * 0.93), (0.012, r * 0.78)],
        "glass",
        24,
    )
    level = 0.01
    for color, z in fill:
        t0, t1 = level / h, z / h
        m.lathe(
            "Drink",
            (0, 0, 0),
            [(level, r * (0.68 + 0.14 * t0)), (z, r * (0.68 + 0.14 * t1))],
            color,
            24,
        )
        level = z
    if ice:
        for i in range(4):
            a = i * 2.3
            o = m.box(
                "Ice",
                (r * 0.42 * cos(a), r * 0.42 * sin(a), level + 0.004 + 0.008 * (i % 2)),
                (r * 0.5,) * 3,
                "E8F7F8",
                0.005,
            )
            o.rotation_euler = (0.4 * i, 0.3, a)


def coffee_glass(m):
    tumbler(m, 0.039, 0.125, [(MILKY, 0.032), ("A5683D", 0.062), (COFFEE, 0.098)])
    m.rod("Straw", (-0.012, 0.004, 0.03), (0.024, -0.008, 0.175), 0.0042, RED)
    m.anchor("grip", (0, 0, 0.065))


def phin(m):
    tumbler(m, 0.038, 0.085, [(MILKY, 0.024), (COFFEE, 0.045)], ice=False)
    m.cyl("Plate", (0, 0, 0.09), 0.049, 0.008, STEEL, 0.003)
    m.cyl("Chamber", (0, 0, 0.123), 0.032, 0.062, STEEL, 0.005)
    m.cyl("Lid", (0, 0, 0.158), 0.036, 0.009, STEEL, 0.003)
    m.ball("Knob", (0, 0, 0.168), (0.009, 0.009, 0.008), INK, 12)
    m.anchor("grip", (0, 0, 0.13))


def tea_glass(m):
    tumbler(m, 0.036, 0.11, [("D99A45", 0.08)])
    m.anchor("grip", (0, 0, 0.055))


def teapot(m):
    m.lathe(
        "Body",
        (0, 0, 0),
        [
            (0, 0.052),
            (0.008, 0.06),
            (0.05, 0.086),
            (0.09, 0.08),
            (0.122, 0.05),
            (0.126, 0.046),
        ],
        "3D8F87",
        32,
    )
    m.cyl("Lid", (0, 0, 0.13), 0.049, 0.016, "2C716D", 0.006)
    m.ball("Knob", (0, 0, 0.149), (0.013, 0.013, 0.012), BRASS, 14)
    m.curve(
        "Spout",
        [(0.07, 0, 0.055), (0.115, 0, 0.075), (0.138, 0, 0.122)],
        0.012,
        "3D8F87",
        [1.4, 1, 0.8],
    )
    m.curve(
        "Handle",
        [(-0.045, 0, 0.116), (-0.03, 0, 0.2), (0.03, 0, 0.2), (0.045, 0, 0.116)],
        0.0075,
        WOOD,
    )
    m.hoop("Band", (0, 0, 0.066), 0.0865, 0.0035, MILK)
    m.anchor("grip", (0, 0, 0.2))
    m.anchor("spout", (0.138, 0, 0.122))


def tea_jug(m):
    m.lathe(
        "Jug",
        (0, 0, 0),
        [(0, 0.055), (0.01, 0.062), (0.2, 0.074), (0.2, 0.069), (0.014, 0.055)],
        "glass",
        28,
    )
    m.lathe("Tea", (0, 0, 0), [(0.016, 0.049), (0.15, 0.061)], "D99A45", 28)
    m.cyl("Lid", (0, 0, 0.205), 0.076, 0.016, RED, 0.006)
    m.curve(
        "Handle",
        [(0.07, 0, 0.17), (0.122, 0, 0.16), (0.122, 0, 0.07), (0.064, 0, 0.05)],
        0.009,
        RED,
    )
    m.anchor("grip", (0.122, 0, 0.115))


def condensed_milk(m):
    m.cyl("Can", (0, 0, 0.042), 0.037, 0.084, STEEL, 0.004)
    m.cyl("Label", (0, 0, 0.042), 0.0378, 0.06, "4C8FC4", 0.002)
    m.cyl("Label stripe", (0, 0, 0.042), 0.0383, 0.02, MILK, 0.002)
    m.cyl("Milk", (0, 0, 0.0825), 0.031, 0.005, MILKY, 0.002)
    m.rod("Spoon", (0.008, 0, 0.06), (0.04, 0.012, 0.13), 0.0035, STEEL)


def water_jug(m):
    for i in (-1, 1):
        for j in (-1, 1):
            m.taper(
                "Leg",
                (i * 0.12, j * 0.12, 0.42),
                (i * 0.145, j * 0.145, 0),
                (0.03, 0.03),
                (0.026, 0.026),
                TEAL,
            )
    m.box("Stand", (0, 0, 0.43), (0.3, 0.3, 0.03), TEAL, 0.01)
    m.cyl("Crock", (0, 0, 0.52), 0.135, 0.155, MILK, 0.02)
    m.lathe(
        "Bottle",
        (0, 0, 0.6),
        [
            (0, 0.05),
            (0.03, 0.055),
            (0.07, 0.13),
            (0.1, 0.136),
            (0.34, 0.136),
            (0.365, 0.12),
        ],
        "79B9DB",
        32,
    )
    for z in (0.74, 0.82, 0.9):
        m.hoop("Rib", (0, 0, z), 0.136, 0.005, "5DA3CB")
    m.rod("Tap", (0, -0.13, 0.49), (0, -0.175, 0.49), 0.012, INK)
    m.box("Tap lever", (0, -0.17, 0.51), (0.016, 0.03, 0.018), RED, 0.004)


def loaf(m, at=(0, 0, 0), yaw=0, length=0.24, filled=False):
    r = length * 0.155
    with m.sub(at, yaw):
        m.lathe(
            "Bread",
            (0, 0, 0),
            [
                (-0.5 * length, r * 0.12),
                (-0.47 * length, r * 0.45),
                (-0.36 * length, r * 0.85),
                (-0.15 * length, r),
                (0.15 * length, r),
                (0.36 * length, r * 0.85),
                (0.47 * length, r * 0.45),
                (0.5 * length, r * 0.12),
            ],
            CRUST,
            20,
        ).rotation_euler.y = pi / 2
        for o in list(m.group.objects)[-1:]:
            o.location.z = r * 0.86
        if not filled:
            for i in range(3):
                o = m.ball(
                    "Score",
                    ((i - 1) * length * 0.22, 0, r * 1.78),
                    (r * 0.5, r * 0.19, r * 0.1),
                    "F6D08C",
                    12,
                )
                o.rotation_euler.z = 0.6


def banh_mi(m):
    with m.sub((0, 0, 0.004)):
        loaf(m, filled=True)
        for i in range(5):
            x = (i - 2) * 0.036
            m.ball(
                "Lettuce",
                (x, -0.026, 0.052),
                (0.027, 0.02, 0.011),
                (LEAF, LIME)[i % 2],
                12,
            )
            m.cyl(
                "Ham", (x + 0.01, -0.02, 0.061), 0.017, 0.007, "F08E86", 0.002, 16
            ).rotation_euler.x = 0.35
        for i in range(3):
            m.rod(
                "Carrot",
                ((i - 1) * 0.055 - 0.02, -0.034, 0.064),
                ((i - 1) * 0.055 + 0.02, -0.03, 0.071),
                0.004,
                "F58B3B",
            )
        m.rod("Chilli", (-0.03, -0.036, 0.072), (0.012, -0.033, 0.076), 0.0045, RED)
    o = m.box("Paper", (0.055, 0, 0.03), (0.145, 0.094, 0.06), MILK, 0.022)
    o.rotation_euler.z = 0.02
    m.box("Paper stripe", (0.02, 0, 0.03), (0.016, 0.0955, 0.0615), RED, 0.02)
    m.anchor("grip", (0.06, 0, 0.03))


def weave(m, r0, r1, h, color="C78F4C", rim="A96D35"):
    m.lathe(
        "Basket",
        (0, 0, 0),
        [
            (0, r0 * 0.94),
            (0.01, r0),
            (h * 0.55, (r0 + r1) / 2 * 1.03),
            (h, r1),
            (h, r1 * 0.94),
            (0.016, r0 * 0.9),
        ],
        color,
        28,
    )
    for i, z in enumerate((0.3, 0.62)):
        r = r0 + (r1 - r0) * z
        m.hoop("Weave", (0, 0, h * z), r * 1.02, h * 0.035, rim)
    m.hoop("Rim", (0, 0, h), r1 * 0.985, h * 0.06, rim)


def bread_basket(m):
    weave(m, 0.16, 0.2, 0.13)
    for i in range(7):
        a = i * tau / 7
        loaf(m, (0.085 * cos(a), 0.085 * sin(a), 0.075 + 0.02 * (i % 2)), a + 1.2, 0.2)
    for i in range(3):
        loaf(m, (0.03 * (i - 1), (i - 1) * 0.05, 0.135), 0.5 + i * 0.25, 0.2)


def bowl(m, color=MILK, band="4C8FC4", r=0.092, h=0.07):
    m.lathe(
        "Bowl",
        (0, 0, 0),
        [
            (0, r * 0.46),
            (0.01, r * 0.5),
            (0.016, r * 0.56),
            (h * 0.55, r * 0.9),
            (h, r),
            (h, r * 0.945),
            (h * 0.5, r * 0.82),
        ],
        color,
        32,
    )
    m.hoop("Band", (0, 0, h * 0.72), r * 0.958, 0.003, band)


def noodles(m, z, color):
    for i in range(7):
        a = i * 0.9
        m.hoop(
            "Noodle",
            (0.022 * cos(a), 0.022 * sin(a), z + 0.0015 * i),
            0.024 + 0.005 * (i % 3),
            0.0035,
            color,
        )


def hu_tieu_bowl(m):
    bowl(m, band=RED)
    m.cyl("Broth", (0, 0, 0.052), 0.082, 0.012, "F0C27A", 0.002)
    noodles(m, 0.06, "FFF3DC")
    for i in range(3):
        a = i * 2 + 0.5
        m.curve(
            "Shrimp",
            [
                (0.05 * cos(a), 0.05 * sin(a), 0.064),
                (0.062 * cos(a + 0.3), 0.062 * sin(a + 0.3), 0.075),
                (0.048 * cos(a + 0.6), 0.048 * sin(a + 0.6), 0.068),
            ],
            0.008,
            "F58A62",
            [1, 1.1, 0.6],
        )
    for i in range(6):
        a = i * 1.1 + 1
        m.ball(
            "Chive",
            (0.04 * cos(a), 0.04 * sin(a), 0.072),
            (0.011, 0.007, 0.004),
            LEAF,
            10,
        )
    m.anchor("surface", (0, 0, 0.07))


def pho_bowl(m):
    bowl(m, band="4C8FC4")
    m.cyl("Broth", (0, 0, 0.052), 0.082, 0.012, "D9964A", 0.002)
    noodles(m, 0.06, "FFF6E4")
    for i in range(4):
        a = i * 1.5
        o = m.ball(
            "Beef",
            (0.045 * cos(a), 0.045 * sin(a), 0.068),
            (0.026, 0.018, 0.006),
            ("B5654E", "D88A74")[i % 2],
            14,
        )
        o.rotation_euler = (0.2, 0.15, a)
    for i in range(8):
        a = i * 0.83 + 0.4
        m.ring(
            "Onion", (0.03 * cos(a) + 0.01, 0.034 * sin(a), 0.0745), 0.007, 0.0022, LEAF
        )
    m.anchor("surface", (0, 0, 0.07))


def herbs(m):
    m.lathe(
        "Plate",
        (0, 0, 0),
        [(0, 0.07), (0.006, 0.08), (0.022, 0.125), (0.022, 0.118), (0.01, 0.07)],
        MILK,
        32,
    )
    for i in range(16):
        a = i * 2.399
        r = 0.02 + 0.0052 * i
        o = m.ball(
            "Leaf",
            (r * cos(a), r * sin(a), 0.045 + 0.004 * ((i * 7) % 5) - r * 0.16),
            (0.036, 0.019, 0.007),
            (LEAF, LIME, "2F7D60")[i % 3],
            12,
        )
        o.rotation_euler = (0.25 * cos(i), -0.35, a)
    for i in range(7):
        a = i * 0.9 + 0.3
        m.rod(
            "Sprout",
            (0.07 * cos(a), 0.07 * sin(a), 0.03),
            (0.1 * cos(a + 0.5), 0.1 * sin(a + 0.5), 0.036),
            0.004,
            MILK,
        )


def lime_dish(m):
    m.lathe(
        "Dish",
        (0, 0, 0),
        [(0, 0.04), (0.005, 0.045), (0.018, 0.07), (0.018, 0.065), (0.008, 0.04)],
        "4C8FC4",
        28,
    )
    for i in range(4):
        a = i * 1.5
        o = m.lathe(
            "Lime",
            (0.03 * cos(a), 0.03 * sin(a), 0.022),
            [(-0.014, 0.008), (-0.008, 0.019), (0.002, 0.021), (0.0025, 0.02)],
            "7DBB4B",
            16,
        )
        m.cyl(
            "Cut face",
            (0.03 * cos(a), 0.03 * sin(a), 0.0245),
            0.0185,
            0.003,
            "DDEB9A",
            0.001,
            16,
        )
        o.rotation_euler.z = a
    for i in range(3):
        m.curve(
            "Chilli",
            [
                (-0.02 + i * 0.014, -0.014, 0.04),
                (0.0 + i * 0.012, 0.005, 0.045),
                (0.018 + i * 0.01, 0.018, 0.038),
            ],
            0.0052,
            RED,
            [1, 1, 0.4],
        )


def sugarcane(m):
    for i in range(9):
        a = i * 2.399
        r = 0.018 + 0.011 * i**0.5 * 1.6
        x, y = r * cos(a), r * sin(a)
        h = 1.5 - 0.05 * (i % 4)
        m.rod(
            "Cane",
            (x * 1.25, y * 1.25, 0),
            (x, y, h),
            0.0175,
            ("C2A04A", CANE, "9C8A45")[i % 3],
        )
        for k in range(1, 6):
            z = k * 0.24 + 0.03 * (i % 3)
            m.cyl(
                "Node",
                (x * (1.25 - 0.25 * z / h), y * (1.25 - 0.25 * z / h), z),
                0.0195,
                0.012,
                "E0CF8A",
                0.004,
                14,
            )
    for z in (0.45, 1.1):
        m.hoop("Tie", (0, 0, z), 0.094, 0.008, RED)


def coconut(m):
    m.lathe(
        "Husk",
        (0, 0, 0),
        [
            (0, 0.055),
            (0.012, 0.07),
            (0.07, 0.085),
            (0.12, 0.066),
            (0.145, 0.034),
            (0.147, 0.03),
        ],
        "F5EFD0",
        9,
    )
    m.cyl("Opening", (0, 0, 0.1475), 0.024, 0.004, MILKY, 0.001)
    m.lathe(
        "Green base",
        (0, 0, 0),
        [(0, 0.057), (0.012, 0.073), (0.05, 0.085)],
        "7DBB4B",
        18,
    )
    m.rod("Straw", (0.004, 0, 0.1), (0.04, 0.012, 0.215), 0.0045, RED)
    m.anchor("grip", (0, 0, 0.075))


def mango_basket(m):
    weave(m, 0.14, 0.19, 0.11)
    for i in range(10):
        a = i * 2.399
        r = 0.045 * i**0.5
        o = m.ball(
            "Mango",
            (r * cos(a), r * sin(a), 0.14 + 0.03 * (i < 3) - 0.1 * r),
            (0.058, 0.043, 0.04),
            ("F7BC3E", "F2A233", "C9CB52")[i % 3],
            18,
        )
        o.rotation_euler = (0.2, 0.15, a * 1.3)


def banana_bunch(m):
    for row in range(2):
        for i in range(6):
            a = (i - 2.5) * 0.26
            y = -0.05 * row
            m.curve(
                "Finger",
                [
                    (0.05 * sin(a), y * 0.3 + 0.03, 0.115),
                    (0.13 * sin(a), y - 0.065, 0.08),
                    (0.17 * sin(a), y - 0.1, 0.025 + 0.018 * row),
                ],
                0.0185,
                ("F6CC45", "F0BC38")[(i + row) % 2],
                [0.55, 1.05, 0.5],
            )
    m.ball("Stem", (0, 0.035, 0.12), (0.035, 0.026, 0.022), "A9A94A", 14)
    m.anchor("grip", (0, 0.035, 0.13))


def dragon_fruit(m):
    weave(m, 0.14, 0.19, 0.11)
    for i in range(6):
        a = i * tau / 5 if i < 5 else 0
        r = 0.095 if i < 5 else 0
        x, y, z = r * cos(a), r * sin(a), 0.14 if i < 5 else 0.19
        m.ball("Fruit", (x, y, z), (0.052, 0.052, 0.062), "E2497B", 18)
        for k in range(7):
            b = k * 2.399
            up = -0.03 + 0.013 * k
            o = m.ball(
                "Scale",
                (x + 0.05 * cos(b), y + 0.05 * sin(b), z + up),
                (0.009, 0.006, 0.022),
                "9CCB57",
                10,
            )
            o.rotation_euler.y = 0.45 * cos(b)
            o.rotation_euler.x = -0.45 * sin(b)


def pineapple(m):
    m.ball("Fruit", (0, 0, 0.088), (0.063, 0.063, 0.088), "EBA637", 24)
    for row in range(6):
        z = 0.026 + row * 0.025
        r = 0.063 * (1 - ((z - 0.088) / 0.09) ** 2) ** 0.5
        for i in range(9):
            a = (i + 0.5 * (row % 2)) * tau / 9
            m.ball(
                "Eye", (r * cos(a), r * sin(a), z), (0.011, 0.011, 0.01), "C97F2B", 8
            )
    for i in range(12):
        a = i * 2.399
        f = i / 12
        o = m.ball(
            "Crown",
            (0.022 * (1 - f) * cos(a), 0.022 * (1 - f) * sin(a), 0.2 + 0.03 * f),
            (0.012, 0.008, 0.044),
            (LEAF, LIME)[i % 2],
            10,
        )
        o.rotation_euler = (-0.7 * (1 - f) * sin(a), 0.7 * (1 - f) * cos(a), 0)
    m.anchor("grip", (0, 0, 0.2))


def watermelon(m):
    o = m.ball("Whole", (-0.1, 0.03, 0.095), (0.115, 0.095, 0.095), "2F7D60", 28)
    for i in range(6):
        a = i * tau / 6
        m.curve(
            "Stripe",
            [
                (
                    -0.1 + 0.108 * u,
                    0.03 + 0.0965 * cos(a) * (1 - u * u) ** 0.5,
                    0.095 + 0.0965 * sin(a) * (1 - u * u) ** 0.5,
                )
                for u in (-0.9, -0.45, 0, 0.45, 0.9)
            ],
            0.006,
            LIME,
        )
    m.lathe(
        "Half",
        (0.11, -0.03, 0.088),
        [(-0.088, 0.016), (-0.07, 0.055), (-0.03, 0.084), (0, 0.09)],
        "2F7D60",
        28,
    )
    m.cyl("Rind", (0.11, -0.03, 0.089), 0.088, 0.005, "E8F0C4", 0.001)
    m.cyl("Flesh", (0.11, -0.03, 0.0915), 0.08, 0.005, "EE5A55", 0.001)
    for i in range(7):
        a = i * tau / 7
        m.ball(
            "Seed",
            (0.11 + 0.045 * cos(a), -0.03 + 0.045 * sin(a), 0.0945),
            (0.005, 0.0035, 0.002),
            INK,
            8,
        )
    assert o


def ice_box(m):
    m.box("Body", (0, 0, 0.18), (0.56, 0.36, 0.34), "E5654F", 0.045)
    m.box("Inner lip", (0, 0, 0.348), (0.54, 0.34, 0.03), MILK, 0.014)
    m.box("Lid", (0, 0, 0.385), (0.58, 0.38, 0.06), MILK, 0.026)
    m.box("Lid recess", (0, 0, 0.415), (0.4, 0.22, 0.008), "E8D9AE", 0.003)
    m.box("Stripe", (0, -0.181, 0.2), (0.4, 0.008, 0.05), MILK, 0.003)
    for s in (-1, 1):
        m.curve(
            "Handle",
            [
                (s * 0.285, -0.08, 0.27),
                (s * 0.325, -0.06, 0.24),
                (s * 0.325, 0.06, 0.24),
                (s * 0.285, 0.08, 0.27),
            ],
            0.011,
            INK,
        )
        m.box("Foot", (s * 0.2, 0, 0.01), (0.07, 0.3, 0.02), INK, 0.006)
    m.anchor("grip_left", (-0.325, 0, 0.24))
    m.anchor("grip_right", (0.325, 0, 0.24))


def tray_inox(m):
    m.box("Tray", (0, 0, 0.005), (0.4, 0.28, 0.01), PALE, 0.004)
    for s in (-1, 1):
        m.rod("Rim", (-0.19, s * 0.136, 0.016), (0.19, s * 0.136, 0.016), 0.0075, STEEL)
        m.rod("Rim", (s * 0.196, -0.13, 0.016), (s * 0.196, 0.13, 0.016), 0.0075, STEEL)
        for t in (-1, 1):
            m.ball("Corner", (s * 0.195, t * 0.135, 0.016), (0.0085,) * 3, STEEL, 12)
    m.anchor("grip_left", (-0.196, 0, 0.016))
    m.anchor("grip_right", (0.196, 0, 0.016))


def chopstick_box(m):
    m.box("Box", (0, 0, 0.055), (0.13, 0.085, 0.11), PALE, 0.01)
    m.box("Band", (0, 0, 0.06), (0.1315, 0.0865, 0.022), TEAL, 0.009)
    m.box("Inside", (0, 0, 0.1095), (0.114, 0.069, 0.004), INK, 0.001)
    for i in range(9):
        x = -0.045 + 0.011 * i
        y = 0.018 * sin(i * 2)
        m.rod(
            "Chopstick",
            (x, y, 0.05),
            (x * 1.18, y + 0.01 * cos(i), 0.225 + 0.008 * (i % 3)),
            0.0038,
            (WOOD, OAK)[i % 2],
        )
    for i in range(3):
        m.rod(
            "Spoon handle",
            (0.046, -0.018 + i * 0.016, 0.06),
            (0.062, -0.024 + i * 0.018, 0.165),
            0.0042,
            STEEL,
        )
        m.ball(
            "Spoon", (0.065, -0.026 + i * 0.019, 0.178), (0.006, 0.013, 0.02), STEEL, 12
        )


def jar(m, x, y, r, h, fill, lid):
    m.cyl("Jar", (x, y, h / 2), r, h, "glass", 0.006, 24)
    m.cyl("Filling", (x, y, h * 0.38), r * 0.88, h * 0.68, fill, 0.005, 24)
    m.cyl("Lid", (x, y, h + 0.007), r * 1.02, 0.018, lid, 0.005, 24)


def bottle(m, x, y, r, h, body, cap, label):
    m.lathe(
        "Bottle",
        (x, y, 0),
        [
            (0, r * 0.9),
            (0.006, r),
            (h * 0.62, r),
            (h * 0.76, r * 0.45),
            (h * 0.95, r * 0.38),
        ],
        body,
        22,
    )
    m.cyl("Label", (x, y, h * 0.32), r * 1.02, h * 0.3, label, 0.002, 22)
    m.cyl("Cap", (x, y, h * 0.975), r * 0.48, h * 0.09, cap, 0.003, 16)


def spice_set(m):
    m.box("Caddy", (0, 0, 0.01), (0.26, 0.12, 0.02), PALE, 0.007)
    m.curve(
        "Handle",
        [
            (0, 0.045, 0.02),
            (0, 0.045, 0.16),
            (0, 0, 0.19),
            (0, -0.045, 0.16),
            (0, -0.045, 0.02),
        ],
        0.005,
        STEEL,
    )
    with m.sub((0, 0, 0.02)):
        jar(m, -0.085, -0.022, 0.029, 0.065, "D9452F", RED)
        jar(m, -0.06, 0.033, 0.024, 0.055, "F2D9A0", MILK)
        bottle(m, 0.05, 0.03, 0.024, 0.16, "8F4A26", RED, MILK)
        bottle(m, 0.09, -0.022, 0.024, 0.14, "D9452F", "4E9E54", "F7C745")
        m.cyl("Pepper", (0.035, -0.032, 0.026), 0.018, 0.052, INK, 0.004, 16)
    m.anchor("grip", (0, 0, 0.19))


def fish_sauce(m):
    bottle(m, 0, 0, 0.036, 0.28, "A85B28", RED, MILK)
    m.box("Emblem", (0, -0.0365, 0.095), (0.03, 0.004, 0.03), "4C8FC4", 0.001)
    m.anchor("grip", (0, 0, 0.12))


def tissue(m):
    m.box("Box", (0, 0, 0.045), (0.16, 0.1, 0.09), "79B9DB", 0.014)
    m.box("Slot", (0, 0, 0.0895), (0.09, 0.02, 0.004), INK, 0.001)
    for s in (-1, 1):
        m.ball(
            "Paper", (s * 0.012, 0, 0.11), (0.03, 0.008, 0.03), "FFFFFF", 14
        ).rotation_euler.y = s * 0.35


def stockpot(m):
    m.cyl("Pot", (0, 0, 0.15), 0.17, 0.3, PALE, 0.014, 40)
    m.hoop("Rim", (0, 0, 0.3), 0.168, 0.008, STEEL)
    m.cyl("Broth", (0, 0, 0.298), 0.158, 0.006, "E2A24F", 0.002, 40)
    for s in (-1, 1):
        m.curve(
            "Handle",
            [
                (s * 0.168, -0.04, 0.22),
                (s * 0.21, -0.028, 0.225),
                (s * 0.21, 0.028, 0.225),
                (s * 0.168, 0.04, 0.22),
            ],
            0.009,
            INK,
        )
    m.rod("Ladle", (0.04, -0.02, 0.29), (0.15, -0.07, 0.47), 0.007, STEEL)
    for i in range(5):
        a = i * 2.4
        m.ring(
            "Onion",
            (0.022 * i * cos(a), 0.022 * i * sin(a), 0.302),
            0.012,
            0.0035,
            LEAF,
        )
    m.anchor("grip_left", (-0.21, 0, 0.225))
    m.anchor("grip_right", (0.21, 0, 0.225))


def gas_stove(m):
    m.box("Body", (0, 0, 0.055), (0.68, 0.36, 0.09), PALE, 0.018)
    for s in (-1, 1):
        m.cyl("Well", (s * 0.17, 0.02, 0.102), 0.115, 0.008, INK, 0.003)
        m.cyl("Burner", (s * 0.17, 0.02, 0.112), 0.05, 0.018, BRASS, 0.005)
        for i in range(4):
            a = i * pi / 2 + 0.78
            m.rod(
                "Trivet",
                (s * 0.17 + 0.035 * cos(a), 0.02 + 0.035 * sin(a), 0.128),
                (s * 0.17 + 0.11 * cos(a), 0.02 + 0.11 * sin(a), 0.128),
                0.0065,
                INK,
            )
        m.rod("Knob", (s * 0.17, -0.178, 0.055), (s * 0.17, -0.205, 0.055), 0.024, INK)
        for t in (-1, 1):
            m.cyl("Foot", (s * 0.29, t * 0.13, 0.006), 0.018, 0.012, INK, 0.003, 14)
    m.anchor("surface", (-0.17, 0.02, 0.1345))


def charcoal_stove(m):
    m.lathe(
        "Clay",
        (0, 0, 0),
        [
            (0, 0.12),
            (0.02, 0.135),
            (0.14, 0.15),
            (0.24, 0.185),
            (0.27, 0.185),
            (0.27, 0.155),
            (0.2, 0.13),
        ],
        "C96F4A",
        36,
    )
    m.box("Air door", (0, -0.14, 0.075), (0.1, 0.03, 0.07), DARK, 0.01)
    for i in range(11):
        a = i * 2.399
        r = 0.035 * i**0.5
        m.ball(
            "Coal",
            (r * cos(a), r * sin(a), 0.232),
            (0.03, 0.027, 0.022),
            ("F26B3A", INK, "8C3B2A")[i % 3],
            10,
        )
    for i in range(7):
        y = (i - 3) * 0.045
        x = (0.172**2 - y * y) ** 0.5
        m.rod("Grill", (-x, y, 0.274), (x, y, 0.274), 0.0045, METAL)
    m.hoop("Grill rim", (0, 0, 0.274), 0.172, 0.006, METAL)


def kettle(m):
    m.lathe(
        "Body",
        (0, 0, 0),
        [(0, 0.085), (0.01, 0.1), (0.06, 0.11), (0.12, 0.09), (0.155, 0.052)],
        STEEL,
        36,
    )
    m.cyl("Lid", (0, 0, 0.158), 0.054, 0.014, STEEL, 0.005)
    m.ball("Knob", (0, 0, 0.176), (0.015, 0.015, 0.014), INK, 14)
    m.curve(
        "Spout",
        [(0.095, 0, 0.065), (0.142, 0, 0.09), (0.168, 0, 0.145)],
        0.015,
        STEEL,
        [1.3, 1, 0.75],
    )
    m.curve(
        "Handle",
        [(-0.07, 0, 0.135), (-0.05, 0, 0.245), (0.05, 0, 0.245), (0.07, 0, 0.135)],
        0.0095,
        INK,
    )
    m.anchor("grip", (0, 0, 0.245))
    m.anchor("spout", (0.168, 0, 0.145))


def cutting_board(m):
    m.cyl("Board", (0, 0, 0.018), 0.15, 0.036, OAK, 0.008, 40)
    m.hoop("Ring", (0, 0, 0.0362), 0.1, 0.0015, WOOD)
    m.box(
        "Blade", (0.02, 0.01, 0.041), (0.17, 0.05, 0.005), STEEL, 0.002
    ).rotation_euler.z = 0.5
    o = m.box("Handle", (-0.085, -0.048, 0.045), (0.09, 0.026, 0.018), DARK, 0.007)
    o.rotation_euler.z = 0.5
    m.anchor("grip", (-0.085, -0.048, 0.045))


def basin(m):
    m.lathe(
        "Basin",
        (0, 0, 0),
        [
            (0, 0.17),
            (0.012, 0.185),
            (0.14, 0.235),
            (0.15, 0.245),
            (0.15, 0.226),
            (0.014, 0.17),
        ],
        "3B82C4",
        40,
    )
    m.cyl("Water", (0, 0, 0.1), 0.212, 0.008, "BFE3EC", 0.002, 40)
    for i in range(3):
        a = i * 2.1
        with m.sub((0.09 * cos(a), 0.09 * sin(a), 0.07 + 0.02 * i), a, 0.9, pitch=0.5):
            bowl(m, band=(RED, "4C8FC4", JADE)[i])
    for i in range(6):
        a = i * 2.4
        m.ball(
            "Foam",
            (0.05 * i**0.5 * cos(a), 0.06 * i**0.5 * sin(a), 0.107),
            (0.024, 0.024, 0.014),
            "FFFFFF",
            12,
        )


def canopy(m, r, z, drop, colors, n=8):
    """A parasol in alternating gores with a soft, scalloped edge."""
    for i in range(n):
        a0, a1 = tau * i / n, tau * (i + 1) / n
        verts, faces = [], []
        rows, cols = 7, 5
        for j in range(rows):
            f = j / (rows - 1)
            for k in range(cols):
                a = a0 + (a1 - a0) * k / (cols - 1)
                sag = 1 - 0.075 * sin(pi * k / (cols - 1)) * f
                verts.append(
                    (r * f * sag * cos(a), r * f * sag * sin(a), z - drop * f**1.7)
                )
        for j in range(rows - 1):
            for k in range(cols - 1):
                p = j * cols + k
                faces.append((p, p + cols, p + cols + 1, p + 1))
        o = m.mesh("Canopy", verts, faces, (0, 0, 0), colors[i % len(colors)])
        mod = o.modifiers.new("Cloth", "SOLIDIFY")
        mod.thickness = 0.012
        mod.offset = -1
        mid = (a0 + a1) / 2
        o = m.box(
            "Valance",
            (r * 0.925 * cos(mid), r * 0.925 * sin(mid), z - drop - 0.045),
            (0.014, r * 2 * sin(pi / n) * 0.96, 0.11),
            colors[i % len(colors)],
            0.006,
        )
        o.rotation_euler.z = mid
        m.rod(
            "Rib",
            (0, 0, z - 0.03),
            (r * 0.97 * cos(a0), r * 0.97 * sin(a0), z - drop - 0.014),
            0.008,
            METAL,
        )
    m.ball("Finial", (0, 0, z + 0.025), (0.03, 0.03, 0.035), BRASS, 14)


def parasol(m):
    m.cyl("Base", (0, 0, 0.045), 0.24, 0.09, INK, 0.02)
    m.cyl("Collar", (0, 0, 0.13), 0.04, 0.1, METAL, 0.01)
    m.cyl("Pole", (0, 0, 1.2), 0.021, 2.34, PALE, 0.004)
    canopy(m, 1.15, 2.36, 0.36, (RED, MILK))
    m.anchor("pole", (0, 0, 1.1))


def menu_board(m):
    for s in (-1, 1):
        with m.sub((0, s * 0.13, 0), pitch=s * 0.16):
            m.box("Frame", (0, 0, 0.48), (0.56, 0.035, 0.94), WOOD, 0.012)
            if s < 0:
                m.box("Board", (0, -0.018, 0.5), (0.48, 0.012, 0.8), "2C5B52", 0.004)
                m.label("THỰC ĐƠN", (0, -0.026, 0.82), 0.078, MILK)
                for i, c in enumerate((BRASS, "79B9DB", "EE7B62", LIME)):
                    z = 0.69 - i * 0.12
                    m.ball("Bullet", (-0.19, -0.025, z), (0.018, 0.006, 0.018), c, 14)
                    m.box(
                        "Line",
                        (-0.03, -0.025, z + 0.012),
                        (0.24, 0.006, 0.018),
                        MILK,
                        0.003,
                    )
                    m.box(
                        "Line",
                        (-0.06, -0.025, z - 0.018),
                        (0.18, 0.006, 0.011),
                        "B9D2C0",
                        0.002,
                    )
                    m.box("Price", (0.175, -0.025, z), (0.075, 0.006, 0.026), c, 0.003)
    m.rod("Hinge", (-0.24, 0, 0.945), (0.24, 0, 0.945), 0.012, METAL)
    m.anchor("panel", (0, -0.16, 0.55))


def price_board(m):
    m.box("Frame", (0, 0, 0), (0.62, 0.035, 0.42), WOOD, 0.012)
    m.box("Board", (0, -0.018, 0), (0.55, 0.012, 0.35), MILK, 0.005)
    m.label("GIÁ", (0, -0.026, 0.115), 0.085, RED)
    for i, c in enumerate((RED, JADE, BRASS)):
        z = 0.035 - i * 0.075
        m.box("Line", (-0.09, -0.025, z), (0.27, 0.006, 0.022), INK, 0.003)
        m.box("Price", (0.17, -0.025, z), (0.11, 0.006, 0.036), c, 0.004)
    for s in (-1, 1):
        m.rod("Chain", (s * 0.22, 0, 0.2), (s * 0.05, 0, 0.36), 0.006, METAL)
    m.hoop("Hook", (0, 0, 0.375), 0.02, 0.005, METAL, "Y")
    m.anchor("panel", (0, -0.03, 0))


def string_lights(m):
    points = [
        (-1.5 + 3 * i / 10, 0, -0.32 * (1 - ((i - 5) / 5) ** 2)) for i in range(11)
    ]
    m.curve("Cable", points, 0.008, INK)
    for i, (x, y, z) in enumerate(points[1:-1]):
        m.cyl("Socket", (x, y, z - 0.03), 0.013, 0.04, INK, 0.004, 14)
        m.ball(
            "Bulb",
            (x, y, z - 0.082),
            (0.032, 0.032, 0.04),
            ("FFD98A", "FFE9B8")[i % 2],
            16,
        )


def non_la(m):
    m.lathe(
        "Cone",
        (0, 0, 0),
        [
            (0, 0.2),
            (0.008, 0.203),
            (0.05, 0.157),
            (0.11, 0.09),
            (0.172, 0.022),
            (0.185, 0.006),
        ],
        "F0DCA9",
        48,
    )
    for i in range(7):
        f = (i + 0.5) / 7
        m.hoop(
            "Rib", (0, 0, 0.012 + 0.16 * f), 0.196 * (1 - f) + 0.016, 0.0026, "D9BD7D"
        )
    m.hoop("Edge", (0, 0, 0.006), 0.201, 0.006, "C99F5B")
    m.anchor("head", (0, 0, 0.06))


def bamboo_basket(m):
    weave(m, 0.2, 0.3, 0.15)
    m.cyl("Cloth", (0, 0, 0.118), 0.262, 0.016, "F6E6C4", 0.006, 36)


def phone(m):
    m.box("Case", (0, 0, 0.085), (0.085, 0.014, 0.17), INK, 0.008)
    m.box("Screen", (0, -0.0065, 0.085), (0.074, 0.006, 0.152), "CFEADF", 0.004)
    m.box("Road", (-0.008, -0.0095, 0.085), (0.01, 0.003, 0.15), "FFFFFF", 0.001)
    m.box("Road", (0.0, -0.0095, 0.06), (0.072, 0.003, 0.01), "FFFFFF", 0.001)
    m.rod("Route", (-0.008, -0.011, 0.03), (-0.008, -0.011, 0.11), 0.003, TEAL)
    m.ball("Pin", (-0.008, -0.012, 0.118), (0.011, 0.005, 0.011), RED, 14)
    m.anchor("grip", (0, 0.007, 0.06))


def umbrella(m):
    m.cyl("Shaft", (0, 0, 0.6), 0.011, 1.16, PALE, 0.003)
    m.curve(
        "Handle",
        [
            (0, 0, 0.06),
            (0, 0, 0.01),
            (0, -0.03, -0.02),
            (0, -0.065, 0.0),
            (0, -0.07, 0.03),
        ],
        0.016,
        WOOD,
    )
    with m.sub((0, 0, 0.57), 0, 0.56):
        canopy(m, 1.02, 1.08, 0.36, ("F7C745", "FFF4CC"))
    m.anchor("grip", (0, 0, 0.07))


MAKE = {
    name: place(fn)
    for name, fn in {
        "coffee_glass": coffee_glass,
        "phin": phin,
        "tea_glass": tea_glass,
        "teapot": teapot,
        "tea_jug": tea_jug,
        "condensed_milk": condensed_milk,
        "water_jug": water_jug,
        "banh_mi": banh_mi,
        "bread_basket": bread_basket,
        "hu_tieu_bowl": hu_tieu_bowl,
        "pho_bowl": pho_bowl,
        "herbs": herbs,
        "lime_dish": lime_dish,
        "sugarcane": sugarcane,
        "coconut": coconut,
        "mango_basket": mango_basket,
        "banana_bunch": banana_bunch,
        "dragon_fruit": dragon_fruit,
        "pineapple": pineapple,
        "watermelon": watermelon,
        "ice_box": ice_box,
        "tray_inox": tray_inox,
        "chopstick_box": chopstick_box,
        "spice_set": spice_set,
        "fish_sauce": fish_sauce,
        "tissue": tissue,
        "stockpot": stockpot,
        "gas_stove": gas_stove,
        "charcoal_stove": charcoal_stove,
        "kettle": kettle,
        "cutting_board": cutting_board,
        "basin": basin,
        "parasol": parasol,
        "menu_board": menu_board,
        "price_board": price_board,
        "string_lights": string_lights,
        "non_la": non_la,
        "bamboo_basket": bamboo_basket,
        "phone": phone,
        "umbrella": umbrella,
    }.items()
}
