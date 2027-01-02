"""Phase 20 townhouse modules. Local origin: front centre, floor of the part.

The facade lies on Y = 0 and faces -Y. Storeys are 3.1 and 2.9 m high, depth is
4 m and lots are 3 or 4 m wide, so any storey, door or awning can be exchanged.
"""

from itertools import pairwise
from math import cos, pi, sin

from kit import BRASS, DARK, INK, METAL, MILK, PAINT, PALE, STEEL, WOOD

DEPTH = 4.0
FLOOR = 0.12
GROUND = 3.1
UPPER = 2.9
LINING = "F4E2BF"
GLASS = "5F8692"
LEAVES = ("4E9E54", "2F7D60", "7DBB4B")


def base(m, s):
    w = s["width"]
    m.box("Slab", (0, DEPTH / 2, FLOOR / 2), (w - 0.01, DEPTH, FLOOR), "D9CDB2", 0.012)
    m.box("Front step", (0, -0.1, 0.03), (w - 0.3, 0.22, 0.06), "C9BB9C", 0.014)
    n = w * 2
    for i in range(n):
        for j in range(8):
            c = ("EBD7B0", "D9B98C")[(i + j) % 2]
            m.box(
                "Floor tile",
                ((i + 0.5) / n * w - w / 2, 0.25 + j * 0.5, FLOOR),
                (w / n - 0.012, 0.488, 0.012),
                c,
                0.004,
            )


def ground(m, s):
    w, c = s["width"], PAINT + s["color"]
    t = 0.14
    for i in (-1, 1):
        m.box(
            "Side wall",
            (i * (w / 2 - t / 2), DEPTH / 2, GROUND / 2),
            (t, DEPTH, GROUND),
            c,
            0.018,
        )
        m.box(
            "Lining",
            (i * (w / 2 - t - 0.01), DEPTH / 2, GROUND / 2),
            (0.02, DEPTH - 0.12, GROUND - 0.1),
            LINING,
            0.002,
        )
        m.box(
            "Skirting",
            (i * (w / 2 - t - 0.026), DEPTH / 2, 0.07),
            (0.014, DEPTH - 0.14, 0.14),
            WOOD,
            0.003,
        )
        m.box(
            "Pillar",
            (i * (w / 2 - 0.14), 0.02, GROUND / 2),
            (0.28, 0.2, GROUND),
            c,
            0.03,
        )
        m.box(
            "Pillar foot",
            (i * (w / 2 - 0.14), 0.0, 0.17),
            (0.31, 0.24, 0.34),
            "B9A98A",
            0.02,
        )
    m.box(
        "Back wall",
        (0, DEPTH - t / 2 - 0.004, GROUND / 2),
        (w - 0.2, t, GROUND - 0.01),
        c,
        0.018,
    )
    m.box(
        "Back lining",
        (0, DEPTH - t - 0.01, GROUND / 2),
        (w - 0.3, 0.02, GROUND - 0.1),
        LINING,
        0.002,
    )
    m.box(
        "Ceiling",
        (0, DEPTH / 2, GROUND - 0.066),
        (w - 0.2, DEPTH - 0.02, 0.12),
        c,
        0.018,
    )
    m.box("Header", (0, 0.03, GROUND - 0.25), (w - 0.01, 0.21, 0.49), c, 0.025)
    m.box("Header band", (0, -0.05, GROUND - 0.035), (w, 0.14, 0.1), MILK, 0.022)
    m.ball("Ceiling lamp", (0, 1.9, GROUND - 0.15), (0.17, 0.17, 0.06), "FFF0C4", 24)
    if s.get("tiled"):
        for i in (-1, 1):
            for k in range(7):
                m.box(
                    "Wall tile",
                    (i * (w / 2 - 0.14), -0.085, 0.5 + k * 0.33),
                    (0.24, 0.016, 0.3),
                    ("BFDCD2", "FFFFFF")[k % 2],
                    0.006,
                )
    m.anchor("sign", (0, -0.1, GROUND - 0.25))
    m.anchor("counter", (0, 2.1, 0))
    m.anchor("upper", (0, 0, GROUND))


def upper(m, s):
    w, c = s["width"], PAINT + s["color"]
    m.box("Wall", (0, DEPTH / 2, UPPER / 2), (w - 0.006, DEPTH, UPPER), c, 0.022)
    m.box("Cornice", (0, -0.03, UPPER - 0.05), (w, 0.2, 0.1), MILK, 0.026)
    m.box("Cornice", (0, -0.015, UPPER - 0.15), (w - 0.03, 0.11, 0.07), MILK, 0.02)
    m.box("Foot band", (0, -0.008, 0.05), (w - 0.01, 0.07, 0.1), MILK, 0.016)
    for i in (-1, 1):
        m.box(
            "Pilaster",
            (i * (w / 2 - 0.1), -0.01, UPPER / 2),
            (0.17, 0.06, UPPER - 0.3),
            MILK if s.get("bay") else c,
            0.016,
        )
    if s.get("tiled"):
        nx, nz = round((w - 0.44) / 0.32), 7
        dx, dz = (w - 0.44) / nx, (UPPER - 0.34) / nz
        for i in range(nx):
            for k in range(nz):
                m.box(
                    "Wall tile",
                    ((i + 0.5) * dx - (w - 0.44) / 2, -0.006, 0.12 + (k + 0.5) * dz),
                    (dx - 0.02, 0.022, dz - 0.02),
                    c,
                    0.01,
                )
    if s.get("bay"):
        for x, z, sx, sz in (
            (0, UPPER - 0.42, 2.9, 0.13),
            (0, 0.42, 2.9, 0.13),
            (-1.4, UPPER / 2, 0.13, 2.0),
            (1.4, UPPER / 2, 0.13, 2.0),
        ):
            m.box("Bay frame", (x, -0.14, z), (sx, 0.32, sz), MILK, 0.024)
    m.anchor("window_left", (-w / 4, 0, 1.35))
    m.anchor("window", (0, 0, 1.35))
    m.anchor("window_right", (w / 4, 0, 1.35))
    m.anchor("upper", (0, 0, UPPER))


def roll(m, s):
    """A corrugated roller shutter between two rails, lowered by `drop`."""
    w = s["width"] - 0.56
    h = GROUND - 0.5
    for i in (-1, 1):
        m.box("Rail", (i * (w / 2 + 0.02), 0.12, h / 2), (0.05, 0.08, h), METAL, 0.008)
    m.box("Roller box", (0, 0.16, h - 0.06), (w + 0.06, 0.24, 0.3), PALE, 0.05)
    bottom = h * (1 - s["drop"])
    n = max(1, round((h - bottom) / 0.1))
    for i in range(n):
        m.box(
            "Slat",
            (0, 0.11 + 0.008 * (i % 2), bottom + (i + 0.5) * (h - bottom) / n),
            (w, 0.034, (h - bottom) / n + 0.008),
            PAINT + s["color"],
            0.014,
        )
    m.box("Bottom bar", (0, 0.1, bottom + 0.03), (w, 0.06, 0.07), METAL, 0.012)
    m.box("Handle", (0, 0.06, bottom + 0.1), (0.16, 0.025, 0.035), INK, 0.008)
    m.anchor("handle", (0, 0.06, bottom + 0.1))


def gate(m, s):
    w, c = s["width"] - 0.56, PAINT + s["color"]
    h = GROUND - 0.5
    for z in (0.02, h - 0.03):
        m.box("Track", (0, 0.1, z), (w, 0.09, 0.04), METAL, 0.008)
    n = 12
    for i in range(n + 1):
        x = -w / 2 + w * i / n
        m.box("Upright", (x, 0.1, h / 2), (0.022, 0.032, h - 0.1), c, 0.006)
    for i in range(n):
        x = -w / 2 + w * (i + 0.5) / n
        for z in (0.45, 1.25, 2.05):
            for d in (-1, 1):
                m.rod(
                    "Lattice",
                    (x - w / n / 2, 0.1, z - d * 0.16),
                    (x + w / n / 2, 0.1, z + d * 0.16),
                    0.009,
                    c,
                )
    m.box("Lock plate", (0, 0.075, 1.05), (0.14, 0.03, 0.2), BRASS, 0.01)
    m.anchor("handle", (0, 0.06, 1.05))


def door_wood(m, s):
    c = PAINT + s["color"]
    m.box("Frame", (0, 0.03, 1.16), (1.5, 0.12, 2.32), MILK, 0.02)
    m.box("Transom", (0, -0.02, 2.12), (1.26, 0.05, 0.24), GLASS, 0.01)
    for i in range(5):
        m.box(
            "Transom bar",
            (-0.5 + i * 0.25, -0.045, 2.12),
            (0.025, 0.02, 0.24),
            MILK,
            0.004,
        )
    for i in (-1, 1):
        m.box("Leaf", (i * 0.315, -0.02, 0.98), (0.61, 0.06, 1.92), c, 0.014)
        for z, h in ((0.42, 0.62), (1.38, 0.92)):
            m.box("Panel", (i * 0.315, -0.052, z), (0.43, 0.02, h), c, 0.01)
        m.ball("Handle", (i * 0.07, -0.085, 1.0), (0.028, 0.03, 0.028), BRASS, 16)
    m.anchor("handle", (-0.07, -0.09, 1.0))


def shopfront(m, s):
    w, c = s["width"] - 0.56, PAINT + s["color"]
    h = GROUND - 0.5
    edges = [-w / 2, -w / 2 + 1.05, -w / 2 + 2.3, w / 2]
    for x in edges:
        m.box("Mullion", (x, 0.1, h / 2), (0.075, 0.1, h), c, 0.014)
    for z in (0.05, h - 0.5, h - 0.03):
        m.box("Rail", (0, 0.1, z), (w, 0.09, 0.075), c, 0.014)
    m.box(
        "Kick panel", ((edges[0] + edges[1]) / 2, 0.1, 0.3), (1.0, 0.07, 0.48), c, 0.012
    )
    m.box(
        "Kick panel",
        ((edges[2] + edges[3]) / 2, 0.1, 0.3),
        (edges[3] - edges[2] - 0.07, 0.07, 0.48),
        c,
        0.012,
    )
    for a, b in pairwise(edges):
        m.box(
            "Pane",
            ((a + b) / 2, 0.1, h / 2),
            (b - a - 0.07, 0.012, h - 0.1),
            "glass",
            0.002,
        )
    m.rod(
        "Pull",
        (edges[2] - 0.13, 0.03, 0.85),
        (edges[2] - 0.13, 0.03, 1.35),
        0.018,
        BRASS,
    )
    m.anchor("handle", (edges[2] - 0.13, 0.03, 1.1))


def sill(m, w, z):
    m.box("Sill", (0, -0.06, z), (w, 0.2, 0.065), MILK, 0.016)


def louver(m, s):
    c = PAINT + s["color"]
    m.box("Frame", (0, 0.0, 0), (1.12, 0.1, 1.5), MILK, 0.018)
    m.box("Dark", (0, -0.045, 0), (0.98, 0.03, 1.36), GLASS, 0.004)
    for i in (-1, 1):
        with m.sub((i * 0.5, -0.06, 0), i * 0.5):
            m.box("Shutter", (-i * 0.235, 0, 0), (0.48, 0.035, 1.34), c, 0.012)
            for k in range(9):
                o = m.box(
                    "Louver",
                    (-i * 0.235, -0.022, -0.54 + k * 0.135),
                    (0.37, 0.022, 0.085),
                    c,
                    0.008,
                )
                o.rotation_euler.x = 0.35
    sill(m, 1.3, -0.79)


def window_glass(m, s):
    c = PAINT + s["color"]
    m.box("Frame", (0, 0.0, 0), (1.5, 0.11, 1.26), c, 0.02)
    for i in (-1, 1):
        m.box("Glass", (i * 0.345, -0.05, 0), (0.63, 0.03, 1.08), GLASS, 0.01)
        m.box("Curtain", (i * 0.53, -0.07, 0.05), (0.2, 0.012, 0.94), "F4E2BF", 0.005)
        o = m.box(
            "Glint",
            (i * 0.345 - 0.08, -0.068, 0.12),
            (0.035, 0.006, 0.6),
            "B9D5D8",
            0.002,
        )
        o.rotation_euler.y = 0.5
    m.box("Meeting rail", (0, -0.065, 0), (0.05, 0.03, 1.14), c, 0.01)
    sill(m, 1.66, -0.67)


def pot(m, x, y, z, k=0, r=0.07):
    m.lathe(
        "Pot",
        (x, y, z),
        [(0, r * 0.68), (r * 1.5, r), (r * 1.65, r * 1.08), (r * 1.65, r * 0.9)],
        ("C96F4A", MILK, "4C8FC4")[k % 3],
        20,
    )
    for i in range(7):
        a = i * 2.4 + k
        o = m.ball(
            "Leaf",
            (
                x + r * 0.75 * cos(a),
                y + r * 0.75 * sin(a),
                z + r * (2.2 + 0.28 * (i % 3)),
            ),
            (r * 0.72, r * 0.42, r * 0.28),
            LEAVES[(i + k) % 3],
            12,
        )
        o.rotation_euler = (0, -0.6, a)
    if k % 3 == 1:
        for i in range(3):
            m.ball(
                "Flower",
                (x + r * cos(i * 2.1), y + r * sin(i * 2.1), z + r * 3),
                (r * 0.27,) * 3,
                ("E98AA0", BRASS)[k % 2],
                12,
            )


def cage(m, s):
    c = PAINT + s["color"]
    m.box("Frame", (0, 0.0, 0), (1.4, 0.1, 1.3), MILK, 0.018)
    for i in (-1, 1):
        m.box("Glass", (i * 0.33, -0.045, 0), (0.6, 0.03, 1.14), GLASS, 0.01)
    for z in (-0.68, 0.0, 0.7):
        for y0, y1, x0, x1 in (
            (-0.46, -0.46, -0.76, 0.76),
            (-0.46, 0, -0.76, -0.76),
            (-0.46, 0, 0.76, 0.76),
        ):
            m.rod("Cage rail", (x0, y0, z), (x1, y1, z), 0.013, c)
    for i in range(11):
        m.rod(
            "Cage bar",
            (-0.76 + i * 0.152, -0.46, -0.68),
            (-0.76 + i * 0.152, -0.46, 0.7),
            0.009,
            c,
        )
    for s_ in (-1, 1):
        for y in (-0.16, -0.31):
            m.rod("Cage bar", (s_ * 0.76, y, -0.68), (s_ * 0.76, y, 0.7), 0.009, c)
    m.box("Cage floor", (0, -0.23, -0.69), (1.52, 0.46, 0.022), METAL, 0.005)
    for i in range(4):
        pot(m, -0.52 + i * 0.35, -0.27, -0.68, i)


def arch(m, s):
    c = PAINT + s["color"]
    pts = [(-0.5, -0.72), (0.5, -0.72)] + [
        (0.5 * cos(a), 0.32 + 0.5 * sin(a)) for a in (pi * i / 16 for i in range(17))
    ]

    def panel(name, k, y, t, color):
        o = m.prism(name, [(x * k, z * k) for x, z in pts], t, color, 0.012, y)
        # The prism extrudes across X. Turn the outline to face the street.
        o.rotation_euler.z = pi / 2
        o.location = (0, y, 0)

    panel("Arch trim", 1.17, 0.0, 0.1, MILK)
    panel("Arch glass", 1.0, -0.045, 0.03, GLASS)
    for i in (-1, 1):
        m.box("Shutter", (i * 0.245, -0.07, -0.2), (0.47, 0.035, 1.0), c, 0.012)
        for k in range(7):
            o = m.box(
                "Louver",
                (i * 0.245, -0.092, -0.6 + k * 0.133),
                (0.36, 0.02, 0.085),
                c,
                0.008,
            )
            o.rotation_euler.x = 0.35
    for a in (pi / 4, pi / 2, 3 * pi / 4):
        m.rod(
            "Fan bar",
            (0, -0.07, 0.33),
            (0.48 * cos(a), -0.07, 0.33 + 0.48 * sin(a)),
            0.013,
            MILK,
        )
    sill(m, 1.34, -0.88)


def vents(m, s):
    c = PAINT + s["color"]
    m.box("Shadow", (0, 0.0, 0), (1.3, 0.04, 1.3), DARK, 0.004)
    for x, z, sx, sz, sy in (
        (0, 0.66, 1.4, 0.08, 0.13),
        (0, -0.66, 1.4, 0.08, 0.13),
        (0.66, 0, 0.08, 1.38, 0.12),
        (-0.66, 0, 0.08, 1.38, 0.12),
    ):
        m.box("Frame", (x, -0.02, z), (sx, sy, sz), MILK, 0.016)
    for i in range(4):
        for k in range(4):
            x, z = (i - 1.5) * 0.31, (k - 1.5) * 0.31
            m.hoop("Block ring", (x, -0.045, z), 0.095, 0.022, c, "Y")
            for dx, dz, sx, sz in (
                (0, 0.145, 0.31, 0.03),
                (0, -0.145, 0.31, 0.03),
                (0.145, 0, 0.03, 0.31),
                (-0.145, 0, 0.03, 0.31),
            ):
                m.box("Block", (x + dx, -0.035, z + dz), (sx, 0.07, sz), c, 0.006)


OUT = 0.78


def balcony_slab(m, w):
    m.box("Slab", (0, -OUT / 2, 0), (w - 0.08, OUT, 0.13), MILK, 0.03)
    for i in (-1, 1):
        m.prism(
            "Bracket",
            [(0, -0.06), (-0.55, -0.06), (-0.1, -0.3), (0, -0.33)],
            0.09,
            MILK,
            0.015,
            i * (w / 2 - 0.4),
        )
    m.anchor("stand", (0, -0.4, 0.065))


def iron(m, s):
    w, c = s["width"], PAINT + s["color"]
    balcony_slab(m, w)
    x, y = w / 2 - 0.1, -OUT + 0.06
    for z in (0.14, 0.95):
        m.rod("Rail", (-x, y, z), (x, y, z), 0.019, c)
        for i in (-1, 1):
            m.rod("Rail", (i * x, y, z), (i * x, 0, z), 0.019, c)
    n = int(x * 2 / 0.13)
    for i in range(n + 1):
        u = -x + 2 * x * i / n
        m.rod("Baluster", (u, y, 0.06), (u, y, 0.95), 0.008 if i % 4 else 0.014, c)
        if i % 4 == 2:
            m.hoop("Scroll", (u, y - 0.004, 0.54), 0.075, 0.009, c, "Y")
    for i in (-1, 1):
        for k in range(1, 5):
            m.rod(
                "Baluster",
                (i * x, y + k * 0.14, 0.06),
                (i * x, y + k * 0.14, 0.95),
                0.008,
                c,
            )


def parapet(m, s):
    w, c = s["width"], PAINT + s["color"]
    balcony_slab(m, w)
    y = -OUT + 0.07
    m.box("Parapet", (0, y, 0.43), (w - 0.1, 0.12, 0.76), c, 0.025)
    for i in (-1, 1):
        m.box(
            "Parapet side",
            (i * (w / 2 - 0.11), -OUT / 2 + 0.02, 0.425),
            (0.116, OUT - 0.07, 0.75),
            c,
            0.025,
        )
    for i in range(3):
        m.box(
            "Inset",
            ((i - 1) * (w - 0.5) / 3, y - 0.064, 0.43),
            ((w - 0.5) / 3 - 0.16, 0.016, 0.4),
            BRASS,
            0.01,
        )
    m.box("Cap", (0, y, 0.84), (w - 0.06, 0.18, 0.07), MILK, 0.02)


def green(m, s):
    w = s["width"]
    iron(m, dict(s, color="FFF4CC"))
    m.box("Planter", (0, -OUT - 0.06, 0.28), (w - 0.5, 0.2, 0.22), "C96F4A", 0.03)
    for i in range(15):
        x = (i / 14 - 0.5) * (w - 0.75)
        o = m.ball(
            "Leaves",
            (x, -OUT - 0.07 - 0.04 * (i % 2), 0.43 + 0.05 * (i % 3)),
            (0.13, 0.1, 0.1),
            LEAVES[i % 3],
            14,
        )
        o.rotation_euler.y = 0.4 * (-1) ** i
        if i % 3 == 0:
            m.ball(
                "Flower",
                (x + 0.05, -OUT - 0.17, 0.49),
                (0.038,) * 3,
                ("E98AA0", "F7C745")[i % 2],
                12,
            )
    for i in range(7):
        x = (i / 6 - 0.5) * (w - 0.85)
        m.curve(
            "Vine",
            [
                (x, -OUT - 0.15, 0.37),
                (x + 0.03, -OUT - 0.19, 0.18),
                (x - 0.02, -OUT - 0.18, -0.08 - 0.1 * (i % 3)),
            ],
            0.011,
            LEAVES[1],
        )
        for k in range(4):
            m.ball(
                "Vine leaf",
                (x + 0.03 * (-1) ** k, -OUT - 0.19, 0.22 - k * (0.09 + 0.02 * (i % 3))),
                (0.038, 0.016, 0.03),
                LEAVES[(i + k) % 3],
                10,
            )


def awning_stripe(m, s):
    w = s["width"] - 0.1
    n = 11 if s["width"] == 4 else 9
    top = [(0.0, 0.0), (-0.35, -0.1), (-0.75, -0.24), (-1.1, -0.41)]
    outline = top + [(y, z - 0.03) for y, z in reversed(top)]
    for i in range(n):
        x = -w / 2 + w * (i + 0.5) / n
        c = (PAINT + s["color"], MILK)[i % 2]
        m.prism("Cloth", outline, w / n + 0.001, c, 0.005, x)
        m.box("Valance", (x, -1.1, -0.51), (w / n - 0.004, 0.02, 0.17), c, 0.009)
    m.box("Wall bar", (0, -0.03, 0.01), (w, 0.07, 0.07), MILK, 0.014)
    for i in (-1, 1):
        m.rod(
            "Arm",
            (i * (w / 2 - 0.05), -0.02, -0.66),
            (i * (w / 2 - 0.05), -1.06, -0.43),
            0.014,
            METAL,
        )


def awning_tin(m, s):
    w, c = s["width"] - 0.06, PAINT + s["color"]
    n = round(w / 0.16)
    for i in range(n):
        x = -w / 2 + w * (i + 0.5) / n
        m.rod("Corrugation", (x, 0.0, 0), (x, -1.15, -0.3), w / n * 0.56, c)
    m.box("Gutter", (0, -1.17, -0.35), (w, 0.08, 0.08), METAL, 0.02)
    for i in (-1, 0, 1):
        x = i * (w / 2 - 0.12)
        m.rod("Bracket", (x, 0, -0.62), (x, -1.0, -0.34), 0.016, INK)
        m.rod("Bracket", (x, 0, -0.1), (x, 0, -0.64), 0.016, INK)


def awning_roll(m, s):
    w, c = s["width"] - 0.2, PAINT + s["color"]
    m.rod("Roller", (-w / 2, -0.1, 0), (w / 2, -0.1, 0), 0.07, METAL)
    top = [
        (-0.08, 0.06),
        (-1.25, -0.3),
        (-1.27, -0.55),
        (-1.25, -0.55),
        (-1.23, -0.33),
        (-0.08, 0.025),
    ]
    m.prism("Cloth", top, w - 0.06, c, 0.006)
    m.rod(
        "Front bar",
        (-w / 2 + 0.03, -1.24, -0.32),
        (w / 2 - 0.03, -1.24, -0.32),
        0.02,
        METAL,
    )
    for i in (-1, 1):
        m.curve(
            "Folding arm",
            [
                (i * (w / 2 - 0.1), -0.05, -0.1),
                (i * (w / 2 - 0.45), -0.62, -0.28),
                (i * (w / 2 - 0.15), -1.22, -0.34),
            ],
            0.018,
            METAL,
        )


def terrace(m, s):
    w, c = s["width"], PAINT + s["color"]
    m.box("Deck", (0, DEPTH / 2, 0.04), (w - 0.006, DEPTH, 0.08), "C98D6B", 0.014)
    m.box("Parapet", (0, 0.07, 0.42), (w - 0.006, 0.14, 0.76), c, 0.02)
    m.box("Parapet", (0, DEPTH - 0.07, 0.42), (w - 0.006, 0.14, 0.76), c, 0.02)
    for i in (-1, 1):
        m.box(
            "Parapet",
            (i * (w / 2 - 0.075), DEPTH / 2, 0.418),
            (0.14, DEPTH - 0.02, 0.75),
            c,
            0.02,
        )
        m.box(
            "Cap",
            (i * (w / 2 - 0.075), DEPTH / 2, 0.815),
            (0.15, DEPTH - 0.02, 0.07),
            MILK,
            0.018,
        )
        m.box("Post", (i * (w / 2 - 0.14), 0.06, 0.5), (0.26, 0.24, 1.0), c, 0.026)
        m.box(
            "Post cap", (i * (w / 2 - 0.14), 0.06, 1.02), (0.28, 0.3, 0.07), MILK, 0.02
        )
    for y in (0.07, DEPTH - 0.07):
        m.box("Cap", (0, y, 0.82), (w - 0.006, 0.2, 0.07), MILK, 0.018)
    n = 5 if w == 4 else 4
    for i in range(n):
        m.hoop(
            "Opening", ((i - (n - 1) / 2) * 0.6, -0.008, 0.45), 0.15, 0.03, MILK, "Y"
        )
    m.anchor("deck", (0, 2, 0.08))


def gable(m, w, rise, c):
    y0, y1 = -0.02, DEPTH
    mid = (y0 + y1) / 2
    for i in (-1, 1):
        m.prism(
            "Gable",
            [(0, 0), (DEPTH, 0), (mid, rise - 0.03)],
            0.12,
            c,
            0.012,
            i * (w / 2 - 0.07),
        )
    m.box("Attic floor", (0, DEPTH / 2, 0.03), (w - 0.01, DEPTH, 0.06), MILK, 0.01)
    return mid


def roof_tile(m, s):
    w, c = s["width"], PAINT + s["color"]
    rise = 1.15
    mid = gable(m, w, rise, MILK)
    over = 0.34
    n = round(w / 0.25)
    rows = 9
    for d in (-1, 1):
        run = mid + over
        for k in range(rows):
            f0, f1 = k / rows, (k + 1) / rows + 0.035
            # Every course overlaps the one below and steps up by a tile.
            y0, y1 = mid + d * run * f0, mid + d * run * min(1.01, f1)
            z0, z1 = (
                rise + 0.07 - rise * 1.14 * f0,
                rise + 0.07 - rise * 1.14 * min(1.01, f1),
            )
            for i in range(n):
                x = -w / 2 + w * (i + 0.5) / n
                m.rod("Tile", (x, y0, z0 - 0.02), (x, y1, z1 + 0.018), w / n * 0.5, c)
    m.rod(
        "Ridge",
        (-w / 2 + 0.02, mid, rise + 0.13),
        (w / 2 - 0.02, mid, rise + 0.13),
        0.105,
        c,
    )
    m.box("Fascia", (0, -over - 0.01, -0.16), (w, 0.06, 0.13), WOOD, 0.014)


def roof_tin(m, s):
    w, c = s["width"], PAINT + s["color"]
    rise = 0.7
    mid = gable(m, w, rise, MILK)
    n = round(w / 0.16)
    for d in (-1, 1):
        for i in range(n):
            x = -w / 2 + w * (i + 0.5) / n
            m.rod(
                "Corrugation",
                (x, mid, rise + 0.04),
                (x, mid + d * (mid + 0.38), -0.12),
                w / n * 0.56,
                c,
            )
    m.box("Ridge cap", (0, mid, rise + 0.1), (w, 0.34, 0.06), c, 0.022)
    m.box("Gutter", (0, -0.42, -0.14), (w, 0.1, 0.1), METAL, 0.025)


def tank(m, s):
    for i in (-1, 1):
        for j in (-1, 1):
            m.rod(
                "Leg", (i * 0.34, j * 0.3, 0), (i * 0.34, j * 0.3, 0.62), 0.025, METAL
            )
        m.rod("Brace", (i * 0.34, -0.3, 0.08), (i * 0.34, 0.3, 0.55), 0.014, METAL)
        m.rod("Saddle", (i * 0.34, -0.33, 0.62), (i * 0.34, 0.33, 0.62), 0.03, METAL)
    o = m.lathe(
        "Tank",
        (0, 0, 1.0),
        [
            (-0.78, 0.06),
            (-0.74, 0.24),
            (-0.66, 0.36),
            (-0.6, 0.38),
            (0.6, 0.38),
            (0.66, 0.36),
            (0.74, 0.24),
            (0.78, 0.06),
        ],
        STEEL,
        36,
    )
    o.rotation_euler.y = pi / 2
    for x in (-0.5, -0.17, 0.17, 0.5):
        m.hoop("Rib", (x, 0, 1.0), 0.383, 0.012, PALE, "X")
    m.cyl("Hatch", (0, 0, 1.4), 0.13, 0.08, STEEL, 0.02)
    m.curve("Pipe", [(0.7, 0, 0.9), (0.86, 0, 0.85), (0.86, 0, 0.02)], 0.022, "4C8FC4")


def board(m, s):
    w, h = s["size"]
    c = PAINT + s["color"]
    m.box("Board", (0, 0, 0), (w, 0.1, h), c, 0.022)
    m.box("Rim", (0, 0.015, 0), (w + 0.07, 0.09, h + 0.07), s["ink"], 0.026)
    m.label(s["text"], (0, -0.056, 0), min(0.36, w / len(s["text"]) * 1.3), s["ink"])
    for i in (-1, 1):
        x = i * (w / 2 - 0.35)
        m.curve(
            "Lamp arm",
            [(x, 0, h / 2 + 0.02), (x, -0.12, h / 2 + 0.17), (x, -0.3, h / 2 + 0.13)],
            0.012,
            INK,
        )
        m.lathe(
            "Shade",
            (x, -0.31, h / 2 + 0.05),
            [(0, 0.075), (0.04, 0.055), (0.075, 0.022)],
            INK,
            18,
        )
        m.ball("Bulb", (x, -0.31, h / 2 + 0.045), (0.042, 0.042, 0.028), "FFE9B8", 14)


def blade(m, s):
    m.box("Light box", (0, -0.42, 0), (0.16, 0.5, 1.9), PAINT + s["color"], 0.045)
    for d in (-1, 1):
        with m.sub((d * 0.082, -0.42, 0), d * pi / 2):
            letters = s["text"].replace(" ", "")
            for i, letter in enumerate(letters):
                z = 0.72 - i * 1.44 / (len(letters) - 1)
                m.label(letter, (0, 0, z), 0.34, s["ink"])
    for z in (-0.6, 0.6):
        m.rod("Bracket", (0, 0.03, z), (0, -0.2, z), 0.022, INK)


def cross(m, s):
    c = PAINT + s["color"]
    with m.sub((0, -0.44, 0), pi / 2):
        for w, h, t, color in (
            (0.62, 0.24, 0.13, MILK),
            (0.24, 0.62, 0.126, MILK),
            (0.55, 0.17, 0.15, c),
            (0.17, 0.55, 0.146, c),
        ):
            m.box("Cross", (0, 0, 0), (w, t, h), color, 0.022)
    m.rod("Bracket", (0, 0.03, 0), (0, -0.16, 0), 0.022, INK)


def air_con(m, s):
    m.box("Body", (0, -0.24, 0.3), (0.82, 0.3, 0.56), PALE, 0.035)
    m.hoop("Guard", (-0.12, -0.395, 0.3), 0.215, 0.012, METAL, "Y")
    for i in range(6):
        a = i * pi / 6
        m.rod(
            "Guard bar",
            (-0.12 - 0.21 * cos(a), -0.398, 0.3 - 0.21 * sin(a)),
            (-0.12 + 0.21 * cos(a), -0.398, 0.3 + 0.21 * sin(a)),
            0.005,
            METAL,
        )
    m.cyl("Fan well", (0, 0, 0), 0.205, 0.012, INK, 0.003, 36).matrix_basis = _face(
        -0.12, -0.389, 0.3
    )
    for k in range(5):
        m.box(
            "Vent", (0.27, -0.392, 0.16 + 0.07 * k), (0.18, 0.012, 0.022), METAL, 0.004
        )
    for i in (-1, 1):
        m.prism(
            "Bracket",
            [(0, 0.02), (-0.42, 0.02), (-0.42, -0.02), (-0.04, -0.2), (0, -0.2)],
            0.035,
            INK,
            0.006,
            i * 0.3,
        )
    m.curve(
        "Pipe",
        [(0.4, -0.2, 0.15), (0.5, -0.12, 0.1), (0.5, -0.03, -0.1), (0.5, 0.02, -0.25)],
        0.018,
        MILK,
    )


def _face(x, y, z):
    from mathutils import Matrix

    return Matrix.Translation((x, y, z)) @ Matrix.Rotation(pi / 2, 4, "X")


def garment(m, x, y, z, color, kind):
    if kind == "shirt":
        m.box("Shirt", (x, y, z - 0.27), (0.34, 0.03, 0.44), color, 0.014)
        for i in (-1, 1):
            o = m.box(
                "Sleeve", (x + i * 0.21, y, z - 0.14), (0.17, 0.028, 0.15), color, 0.013
            )
            o.rotation_euler.y = i * 0.5
    elif kind == "trousers":
        for i in (-1, 1):
            m.box(
                "Trouser leg",
                (x + i * 0.075, y, z - 0.38),
                (0.14, 0.03, 0.66),
                color,
                0.013,
            )
        m.box("Waist", (x, y, z - 0.08), (0.29, 0.034, 0.12), color, 0.013)
    else:
        m.box("Towel", (x, y, z - 0.25), (0.3, 0.035, 0.48), color, 0.013)
        m.box(
            "Towel stripe", (x, y - 0.002, z - 0.42), (0.302, 0.037, 0.035), MILK, 0.004
        )


def laundry(m, s):
    y = -0.34
    m.rod("Pole", (-1.05, y, 0), (1.05, y, 0), 0.016, "C2A04A")
    for i in (-1, 1):
        m.rod("Bracket", (i * 0.95, 0.02, -0.05), (i * 0.95, y, 0), 0.013, INK)
    for x, c, k in (
        (-0.74, "FFFFFF", "shirt"),
        (-0.25, "4C8FC4", "trousers"),
        (0.22, "E98AA0", "shirt"),
        (0.68, "F7C745", "towel"),
    ):
        garment(m, x, y, 0.02, c, k)


def lantern(m, s):
    m.rod("Cord", (0, 0, 0), (0, 0, -0.24), 0.006, INK)
    m.cyl("Cap", (0, 0, -0.25), 0.07, 0.03, BRASS, 0.008)
    m.ball("Lantern", (0, 0, -0.41), (0.18, 0.18, 0.155), PAINT + s["color"], 32)
    for i in range(8):
        a = i * pi / 4
        m.curve(
            "Rib",
            [
                (0.05 * cos(a), 0.05 * sin(a), -0.26),
                (0.155 * cos(a), 0.155 * sin(a), -0.33),
                (0.183 * cos(a), 0.183 * sin(a), -0.41),
                (0.155 * cos(a), 0.155 * sin(a), -0.49),
                (0.05 * cos(a), 0.05 * sin(a), -0.56),
            ],
            0.0045,
            BRASS,
        )
    m.cyl("Cap", (0, 0, -0.57), 0.06, 0.028, BRASS, 0.008)
    m.cyl("Tassel", (0, 0, -0.68), 0.017, 0.2, BRASS, 0.006, 14)


def meter(m, s):
    m.box("Box", (0, -0.07, 0), (0.24, 0.14, 0.34), PALE, 0.03)
    m.box("Window", (0, -0.143, 0.05), (0.16, 0.012, 0.13), INK, 0.008)
    m.box("Dial", (0, -0.151, 0.06), (0.12, 0.006, 0.04), MILK, 0.002)
    m.box("Label", (0, -0.144, -0.1), (0.13, 0.01, 0.06), BRASS, 0.004)
    m.rod("Pipe", (0.05, -0.04, -0.15), (0.05, -0.04, -0.85), 0.02, METAL)
    m.rod("Pipe", (-0.05, -0.04, 0.15), (-0.05, -0.04, 0.7), 0.02, METAL)


def plant_shelf(m, s):
    for k, (y, z) in enumerate(((0.16, 0.56), (0.0, 0.33), (-0.16, 0.1))):
        m.box("Shelf", (0, y, z), (1.1, 0.19, 0.03), WOOD, 0.008)
        for i in range(4 if k != 1 else 3):
            n = 4 if k != 1 else 3
            pot(m, (i - (n - 1) / 2) * 0.28, y, z + 0.015, i + k, 0.075)
    for i in (-1, 1):
        m.rod("Leg", (i * 0.5, 0.2, 0), (i * 0.5, 0.2, 0.56), 0.016, INK)
        m.rod("Side", (i * 0.5, -0.24, 0.05), (i * 0.5, 0.2, 0.56), 0.016, INK)
        m.rod("Foot", (i * 0.5, -0.24, 0.0), (i * 0.5, -0.24, 0.1), 0.016, INK)


def wall_lamp(m, s):
    c = PAINT + s["color"]
    m.cyl("Mount", (0, 0, 0), 0.06, 0.03, c, 0.008).matrix_basis = _face(0, -0.012, 0)
    m.curve(
        "Arm",
        [(0, -0.02, 0), (0, -0.14, 0.14), (0, -0.27, 0.12), (0, -0.28, 0.04)],
        0.014,
        c,
    )
    m.lathe(
        "Shade",
        (0, -0.28, -0.1),
        [(0, 0.15), (0.03, 0.13), (0.1, 0.055), (0.15, 0.028)],
        c,
        28,
    )
    m.ball("Bulb", (0, -0.28, -0.11), (0.06, 0.06, 0.05), "FFE9B8", 18)


MAKE = {
    "base": base,
    "ground": ground,
    "upper": upper,
    "roll": roll,
    "gate": gate,
    "door_wood": door_wood,
    "shopfront": shopfront,
    "window_louver": louver,
    "window_glass": window_glass,
    "window_cage": cage,
    "window_arch": arch,
    "vent_blocks": vents,
    "balcony_iron": iron,
    "balcony_wall": parapet,
    "balcony_green": green,
    "awning_stripe": awning_stripe,
    "awning_tin": awning_tin,
    "awning_roll": awning_roll,
    "terrace": terrace,
    "roof_tile": roof_tile,
    "roof_tin": roof_tin,
    "water_tank": tank,
    "sign_blade": blade,
    "sign_cross": cross,
    "sign": board,
    "air_con": air_con,
    "laundry": laundry,
    "lantern": lantern,
    "meter": meter,
    "plant_shelf": plant_shelf,
    "wall_lamp": wall_lamp,
}


def maker(key):
    """Longest registered prefix. `awning_tin_4` uses `awning_tin`."""
    return MAKE[max((k for k in MAKE if key.startswith(k)), key=len)]
