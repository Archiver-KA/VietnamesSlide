"""Shop interiors. Furniture backs onto +Y walls and opens towards -Y."""

from math import pi

import sidewalk_goods as goods
from house_parts import garment, pot
from kit import BRASS, DARK, INK, METAL, MILK, OAK, PAINT, PALE, RED, STEEL, TEAL, WOOD

BRIGHT = (RED, "F7C745", "5FA55A", "4C8FC4", "EE7B62", "8C6A9E", "79B9DB")


def counter(m, w, d, h, color, *, top=OAK, slats=True):
    m.box("Counter", (0, 0, h / 2), (w - 0.06, d - 0.08, h - 0.04), color, 0.02)
    m.box("Kick", (0, 0.0, 0.05), (w - 0.1, d - 0.05, 0.1), INK, 0.01)
    m.box("Top", (0, 0, h), (w, d, 0.055), top, 0.018)
    if slats:
        n = round(w / 0.16)
        for i in range(n):
            m.box(
                "Slat",
                ((i + 0.5) / n * (w - 0.1) - (w - 0.1) / 2, -d / 2 + 0.032, h * 0.53),
                (0.085, 0.022, h * 0.76),
                color,
                0.009,
            )
    m.anchor("counter", (0, 0, h + 0.028))
    m.anchor("staff", (0, d / 2 + 0.36, 0))
    m.anchor("customer", (0, -d / 2 - 0.42, 0))


def counter_cafe(m, s):
    h = 0.82
    counter(m, 1.9, 0.6, h, PAINT + s["color"])
    z = h + 0.028
    # Espresso machine.
    m.box("Machine", (-0.55, 0.06, z + 0.2), (0.52, 0.36, 0.3), RED, 0.05)
    m.box("Machine top", (-0.55, 0.06, z + 0.36), (0.48, 0.34, 0.035), STEEL, 0.012)
    m.box("Drip tray", (-0.55, -0.1, z + 0.025), (0.5, 0.3, 0.05), STEEL, 0.012)
    for i in (-1, 1):
        m.cyl(
            "Group head", (-0.55 + i * 0.13, -0.15, z + 0.17), 0.04, 0.05, STEEL, 0.01
        )
        m.rod(
            "Portafilter",
            (-0.55 + i * 0.13, -0.15, z + 0.14),
            (-0.55 + i * 0.13, -0.31, z + 0.13),
            0.014,
            INK,
        )
        m.lathe(
            "Cup",
            (-0.55 + i * 0.13, -0.13, z + 0.05),
            [(0, 0.024), (0.045, 0.034), (0.045, 0.03)],
            MILK,
            18,
        )
        m.lathe(
            "Warm cup",
            (-0.55 + i * 0.1, 0.06, z + 0.38),
            [(0, 0.03), (0.06, 0.042), (0.06, 0.037)],
            ("F7C745", "79B9DB")[i > 0],
            18,
        )
    m.ball("Gauge", (-0.55, -0.125, z + 0.27), (0.035, 0.012, 0.035), MILK, 18)
    # Grinder with its bean hopper.
    m.box("Grinder", (-0.13, 0.09, z + 0.14), (0.15, 0.2, 0.28), INK, 0.03)
    m.lathe(
        "Hopper",
        (-0.13, 0.09, z + 0.28),
        [(0, 0.05), (0.13, 0.085), (0.16, 0.085)],
        "8C5A3C",
        22,
    )
    for i in range(3):
        with m.sub((0.17 + i * 0.17, 0.05, z), scale=1.1):
            goods.phin(m)
    with m.sub((0.7, -0.02, z), 0.3, 1.1):
        goods.condensed_milk(m)
    for i in range(2):
        with m.sub((0.2 + i * 0.13, -0.17, z), i, 1.05):
            goods.coffee_glass(m)
    with m.sub((0.62, -0.18, z), 0.1):
        goods.tray_inox(m)


def cashier(m, s):
    h = 0.82
    counter(m, 1.15, 0.56, h, PAINT + s["color"])
    z = h + 0.028
    m.box("Till drawer", (-0.16, 0.04, z + 0.05), (0.38, 0.36, 0.1), PALE, 0.02)
    o = m.box("Till screen", (-0.16, 0.05, z + 0.25), (0.34, 0.035, 0.24), INK, 0.018)
    o.rotation_euler.x = 0.22
    m.rod("Till neck", (-0.16, 0.07, z + 0.08), (-0.16, 0.07, z + 0.2), 0.022, INK)
    # A practice code made of blocks that no scanner can read.
    o = m.box("Code stand", (0.27, -0.12, z + 0.13), (0.19, 0.016, 0.25), MILK, 0.012)
    m.box("Code foot", (0.27, -0.11, z + 0.01), (0.2, 0.1, 0.02), TEAL, 0.007)
    for i in range(5):
        for k in range(5):
            if (i * 3 + k * 5 + i * k) % 4 < 2:
                m.box(
                    "Code block",
                    (0.214 + i * 0.028, -0.1305, z + 0.105 + k * 0.028),
                    (0.024, 0.006, 0.024),
                    INK,
                    0.002,
                )
    m.box("Code title", (0.27, -0.1305, z + 0.055), (0.13, 0.006, 0.022), TEAL, 0.002)
    m.lathe(
        "Tip jar",
        (0.45, 0.04, z),
        [(0, 0.045), (0.12, 0.055), (0.12, 0.05)],
        "79B9DB",
        20,
    )
    for i in range(3):
        o = m.box(
            "Note",
            (0.45, 0.035 + i * 0.012, z + 0.13),
            (0.06, 0.004, 0.07),
            ("5FA55A", "EE7B62", "4C8FC4")[i],
            0.002,
        )
        o.rotation_euler.y = (i - 1) * 0.3
    pot(m, -0.46, 0.0, z, 1, 0.05)


def rack(m, w, h, d, levels, frame, board=OAK, back=None):
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(
                "Post",
                (i * (w / 2 - 0.02), j * (d / 2 - 0.02), h / 2),
                (0.04, 0.04, h),
                frame,
                0.008,
            )
    if back:
        m.box(
            "Back", (0, d / 2 - 0.012, h / 2), (w - 0.06, 0.02, h - 0.06), back, 0.005
        )
    for z in levels:
        m.box("Shelf", (0, 0, z), (w - 0.01, d, 0.035), board, 0.008)


def shelf_cafe(m, s):
    c = PAINT + s["color"]
    for z in (0, 0.42):
        m.box("Wall shelf", (0, -0.13, z), (1.9, 0.26, 0.04), c, 0.01)
        for i in (-1, 1):
            m.prism(
                "Bracket",
                [(0, -0.02), (-0.22, -0.02), (0, -0.17)],
                0.03,
                INK,
                0.006,
                i * 0.75,
            )
    for i in range(5):
        m.cyl(
            "Coffee jar",
            (-0.78 + i * 0.17, -0.13, 0.125),
            0.062,
            0.21,
            ("8C5A3C", "B9713F", "5B3423")[i % 3],
            0.014,
            24,
        )
        m.cyl("Jar lid", (-0.78 + i * 0.17, -0.13, 0.24), 0.066, 0.03, BRASS, 0.008, 24)
    for i in range(4):
        for k in range(2):
            m.lathe(
                "Cup",
                (0.2 + i * 0.12, -0.13, 0.02 + k * 0.05),
                [(0, 0.032), (0.07, 0.046), (0.07, 0.041)],
                (MILK, "79B9DB", "EE7B62")[i % 3],
                18,
            )
    for i in range(4):
        m.box(
            "Tea box",
            (-0.74 + i * 0.19, -0.13, 0.53),
            (0.15, 0.12, 0.18),
            ("2F8F7B", RED, "F7C745", "4C8FC4")[i],
            0.01,
        )
    pot(m, 0.25, -0.13, 0.44, 0, 0.07)
    with m.sub((0.62, -0.12, 0.44), scale=0.95):
        goods.teapot(m)
    m.box("Menu frame", (0, -0.02, 1.02), (1.5, 0.05, 0.72), WOOD, 0.015)
    m.box("Menu", (0, -0.045, 1.02), (1.4, 0.02, 0.62), "2C5B52", 0.006)
    m.label("THỰC ĐƠN", (0, -0.058, 1.23), 0.12, MILK)
    for i in range(6):
        x, z = -0.35 + 0.7 * (i % 2), 1.08 - (i // 2) * 0.14
        m.box("Line", (x - 0.06, -0.057, z), (0.36, 0.006, 0.028), MILK, 0.003)
        m.box("Price", (x + 0.22, -0.057, z), (0.12, 0.006, 0.036), BRASS, 0.004)


def bread_rack(m, s):
    levels = (0.16, 0.58, 1.0, 1.42)
    rack(m, 1.35, 1.72, 0.46, levels, METAL, OAK)
    m.box("Crown", (0, 0, 1.72), (1.38, 0.48, 0.06), RED, 0.015)
    for k, z in enumerate(levels):
        m.box("Tray lip", (0, -0.215, z + 0.03), (1.3, 0.02, 0.05), WOOD, 0.006)
        if k % 2:
            for i in range(8):
                goods.loaf(
                    m, (-0.55 + i * 0.157, 0, z + 0.02), pi / 2 + 0.08 * (-1) ** i, 0.3
                )
        else:
            for i in range(10):
                m.ball(
                    "Bun",
                    (-0.5 + (i % 5) * 0.25, -0.1 + (i // 5) * 0.2, z + 0.055),
                    (0.085, 0.085, 0.055),
                    ("DB9346", "EBA85A")[i % 2],
                    18,
                )
                m.ball(
                    "Glaze",
                    (-0.5 + (i % 5) * 0.25, -0.1 + (i // 5) * 0.2, z + 0.09),
                    (0.04, 0.04, 0.024),
                    "F6D08C",
                    12,
                )


def kitchen_pho(m, s):
    h = 0.8
    counter(m, 1.9, 0.62, h, PALE, top=STEEL, slats=False)
    for i in range(4):
        m.box(
            "Cabinet door",
            ((i - 1.5) * 0.45, -0.275, 0.42),
            (0.42, 0.02, 0.56),
            STEEL,
            0.012,
        )
        m.rod(
            "Cabinet pull",
            ((i - 1.5) * 0.45 - 0.07, -0.3, 0.6),
            ((i - 1.5) * 0.45 + 0.07, -0.3, 0.6),
            0.009,
            METAL,
        )
    z = h + 0.028
    with m.sub((-0.52, 0.03, z)):
        goods.gas_stove(m)
    with m.sub((-0.69, 0.05, z + 0.13), scale=0.96):
        goods.stockpot(m)
    with m.sub((-0.33, 0.05, z + 0.13), 0.7, 0.72):
        goods.stockpot(m)
    with m.sub((0.17, -0.08, z), 0.3):
        goods.cutting_board(m)
    for i in range(2):
        for k in range(4):
            with m.sub((0.48 + i * 0.22, 0.12, z + k * 0.027)):
                goods.bowl(m, band=("4C8FC4", RED)[i])
    with m.sub((0.48, -0.15, z), 0.2):
        goods.herbs(m)
    with m.sub((0.78, -0.14, z), 0.2, 0.95):
        goods.pho_bowl(m)
    # Extraction hood.
    m.taper(
        "Hood",
        (-0.52, 0.12, 2.0),
        (-0.52, 0.08, 1.72),
        (0.4, 0.3),
        (0.95, 0.52),
        STEEL,
        0.015,
    )
    m.box("Hood lip", (-0.52, 0.08, 1.7), (0.97, 0.54, 0.06), PALE, 0.015)
    m.box("Duct", (-0.52, 0.14, 2.3), (0.26, 0.24, 0.66), STEEL, 0.02)
    for i in range(4):
        m.rod(
            "Hook",
            (0.1 + i * 0.17, 0.27, 1.55),
            (0.1 + i * 0.17, 0.27, 1.45),
            0.006,
            METAL,
        )
        m.rod(
            "Tool",
            (0.1 + i * 0.17, 0.26, 1.47),
            (0.1 + i * 0.17, 0.26, 1.2),
            0.01,
            (STEEL, WOOD)[i % 2],
        )
        m.ball(
            "Tool head",
            (0.1 + i * 0.17, 0.25, 1.17),
            (0.045, 0.02, 0.055),
            (STEEL, WOOD)[i % 2],
            16,
        )
    m.rod("Tool rail", (0, 0.28, 1.56), (0.72, 0.28, 1.56), 0.012, METAL)


def goods_row(m, z, d, k, w=1.3):
    x = -w / 2 + 0.05
    i = 0
    while x < w / 2 - 0.1:
        kind = (i * 2 + k) % 3
        c = BRIGHT[(i * 3 + k * 2) % len(BRIGHT)]
        if kind == 0:
            m.box("Box", (x + 0.075, -0.03, z + 0.13), (0.14, d * 0.6, 0.25), c, 0.01)
            m.box(
                "Box label",
                (x + 0.075, -0.03 - d * 0.3, z + 0.14),
                (0.1, 0.008, 0.09),
                MILK,
                0.003,
            )
            x += 0.17
        elif kind == 1:
            for j in range(2):
                m.cyl(
                    "Can",
                    (x + 0.05 + j * 0.105, -0.06, z + 0.075),
                    0.045,
                    0.14,
                    c,
                    0.008,
                    20,
                )
                m.cyl(
                    "Can band",
                    (x + 0.05 + j * 0.105, -0.06, z + 0.075),
                    0.0462,
                    0.05,
                    MILK,
                    0.002,
                    20,
                )
            x += 0.23
        else:
            for j in range(2):
                m.lathe(
                    "Bottle",
                    (x + 0.05 + j * 0.1, -0.06, z),
                    [
                        (0, 0.036),
                        (0.006, 0.04),
                        (0.16, 0.04),
                        (0.2, 0.018),
                        (0.25, 0.016),
                    ],
                    c,
                    18,
                )
                m.cyl(
                    "Cap",
                    (x + 0.05 + j * 0.1, -0.06, z + 0.255),
                    0.02,
                    0.025,
                    MILK,
                    0.005,
                    14,
                )
            x += 0.22
        i += 1


def shelf_grocery(m, s):
    levels = (0.12, 0.52, 0.92, 1.32, 1.72)
    rack(m, 1.4, 1.92, 0.42, levels, PAINT + s["color"], MILK, "F4E2BF")
    for k, z in enumerate(levels[:-1]):
        goods_row(m, z + 0.018, 0.42, k)
        for i in range(6):
            m.box(
                "Price tag",
                (-0.55 + i * 0.22, -0.214, z),
                (0.07, 0.008, 0.035),
                ("F7C745", MILK)[i % 2],
                0.003,
            )
    for i in range(3):
        m.box("Carton", (-0.42 + i * 0.42, 0, 1.87), (0.38, 0.34, 0.24), OAK, 0.014)


def snack_rack(m, s):
    m.rod("Rail", (-0.75, 0, 0), (0.75, 0, 0), 0.014, METAL)
    for i in (-1, 1):
        m.rod("Hanger", (i * 0.7, 0, 0), (i * 0.7, 0, 0.3), 0.008, METAL)
    for i in range(7):
        x = (i - 3) * 0.22
        m.rod("String", (x, 0, 0), (x, 0, -0.78), 0.004, INK)
        for k in range(4):
            o = m.box(
                "Packet",
                (x, -0.015, -0.12 - k * 0.2),
                (0.15, 0.035, 0.165),
                BRIGHT[(i * 2 + k) % len(BRIGHT)],
                0.014,
            )
            o.rotation_euler.y = 0.07 * (-1) ** (i + k)
            m.ball(
                "Packet logo",
                (x, -0.034, -0.12 - k * 0.2),
                (0.04, 0.007, 0.04),
                MILK,
                14,
            )


def fridge(m, s):
    c = PAINT + s["color"]
    m.box("Body back", (0, 0.24, 0.95), (0.8, 0.06, 1.8), MILK, 0.015)
    for i in (-1, 1):
        m.box("Body side", (i * 0.37, 0, 0.95), (0.06, 0.52, 1.8), c, 0.02)
    m.box("Top light", (0, -0.01, 1.77), (0.8, 0.55, 0.22), c, 0.03)
    m.label("NƯỚC MÁT", (0, -0.292, 1.77), 0.105, MILK)
    m.box("Base", (0, 0, 0.1), (0.78, 0.52, 0.16), c, 0.02)
    for k in range(4):
        z = 0.24 + k * 0.36
        m.box("Shelf", (0, 0.02, z), (0.69, 0.42, 0.018), STEEL, 0.004)
        for i in range(6):
            b = BRIGHT[(i // 2 + k * 2) % len(BRIGHT)]
            m.lathe(
                "Bottle",
                (-0.28 + i * 0.112, -0.08, z + 0.01),
                [
                    (0, 0.038),
                    (0.008, 0.043),
                    (0.16, 0.043),
                    (0.2, 0.02),
                    (0.235, 0.018),
                ],
                b,
                18,
            )
            m.cyl(
                "Cap",
                (-0.28 + i * 0.112, -0.08, z + 0.255),
                0.022,
                0.025,
                MILK,
                0.005,
                14,
            )
    m.box("Door glass", (0, -0.262, 0.93), (0.72, 0.012, 1.44), "glass", 0.002)
    for i in (-1, 1):
        m.box("Door frame", (i * 0.365, -0.265, 0.93), (0.035, 0.03, 1.46), PALE, 0.008)
    m.rod("Handle", (0.33, -0.31, 0.8), (0.33, -0.31, 1.2), 0.014, INK)
    m.anchor("handle", (0.33, -0.31, 1.0))


def mannequin(m, s):
    c = PAINT + s["color"]
    m.cyl("Base", (0, 0, 0.02), 0.2, 0.04, WOOD, 0.012, 32)
    m.rod("Pole", (0, 0, 0.03), (0, 0, 0.66), 0.018, BRASS)
    # Long tunic: bust, waist, then front and back panels over trousers.
    for i in (-1, 1):
        m.lathe(
            "Trousers",
            (i * 0.07, 0, 0.2),
            [(0, 0.072), (0.35, 0.062), (0.52, 0.075)],
            MILK,
            20,
        )
    m.lathe(
        "Ao dai body",
        (0, 0, 0.66),
        [
            (0, 0.155),
            (0.05, 0.152),
            (0.18, 0.112),
            (0.34, 0.142),
            (0.44, 0.14),
            (0.5, 0.1),
            (0.53, 0.052),
            (0.58, 0.045),
        ],
        c,
        32,
    )
    for d in (-1, 1):
        m.prism(
            "Panel",
            [(d * 0.09, 0.78), (d * 0.147, 0.76), (d * 0.205, 0.17), (d * 0.185, 0.17)],
            0.29,
            c,
            0.008,
        )
    for i in (-1, 1):
        m.curve(
            "Sleeve",
            [
                (i * 0.11, 0, 1.12),
                (i * 0.175, -0.01, 1.03),
                (i * 0.215, -0.03, 0.82),
                (i * 0.24, -0.07, 0.62),
            ],
            0.041,
            c,
            [1.1, 1, 0.92, 0.9],
        )
    m.cyl("Neck", (0, 0, 1.27), 0.036, 0.07, OAK, 0.008)
    m.ball("Finial", (0, 0, 1.325), (0.04, 0.04, 0.03), WOOD, 18)
    for i in range(5):
        m.ball(
            "Embroidery",
            (-0.05 + 0.03 * i, -0.184 - 0.003 * (2 - i), 0.34 + 0.05 * i),
            (0.019, 0.006, 0.019),
            ("F7C745", "FFFFFF")[i % 2],
            12,
        )
    m.curve(
        "Tape",
        [
            (-0.055, -0.1, 0.95),
            (-0.05, -0.02, 1.2),
            (0.05, -0.02, 1.2),
            (0.06, -0.12, 0.9),
        ],
        0.008,
        "F7C745",
    )


def sewing_machine(m, s):
    m.box("Table", (0, 0, 0.6), (1.05, 0.5, 0.045), OAK, 0.014)
    for i in (-1, 1):
        for d in (-1, 1):
            m.rod(
                "Leg", (i * 0.43, d * 0.2, 0.58), (i * 0.43, -d * 0.2, 0.02), 0.017, INK
            )
        m.rod("Foot", (i * 0.43, -0.22, 0.016), (i * 0.43, 0.22, 0.016), 0.016, INK)
    m.rod("Treadle bar", (-0.43, 0, 0.3), (0.43, 0, 0.3), 0.013, INK)
    m.box("Treadle", (0, -0.03, 0.1), (0.4, 0.24, 0.025), INK, 0.01)
    m.wheel(
        "Belt wheel",
        (0.33, 0.04, 0.3),
        0.17,
        0.02,
        spokes=6,
        tyre=INK,
        rim=INK,
        hub=METAL,
    )
    z = 0.622
    m.box("Machine bed", (0.02, 0.05, z + 0.035), (0.5, 0.18, 0.07), TEAL, 0.02)
    m.curve(
        "Machine arm",
        [
            (0.22, 0.05, z + 0.05),
            (0.22, 0.05, z + 0.25),
            (0.05, 0.05, z + 0.29),
            (-0.15, 0.05, z + 0.27),
        ],
        0.056,
        TEAL,
        [1.15, 1, 0.95, 0.95],
    )
    m.box("Needle head", (-0.16, 0.05, z + 0.21), (0.09, 0.1, 0.19), TEAL, 0.026)
    m.rod("Needle", (-0.16, 0.05, z + 0.07), (-0.16, 0.05, z + 0.14), 0.008, STEEL)
    m.wheel("Hand wheel", (0.3, 0.05, z + 0.22), 0.075, 0.03, tyre=INK, rim=STEEL)
    m.rod("Gold line", (-0.1, -0.008, z + 0.3), (0.18, -0.008, z + 0.28), 0.006, BRASS)
    for i, c in enumerate((RED, "F7C745", "4C8FC4")):
        m.cyl("Thread", (-0.42 + i * 0.07, 0.15, z + 0.04), 0.026, 0.07, c, 0.006, 18)
    o = m.box("Cloth", (-0.22, -0.06, z + 0.078), (0.42, 0.3, 0.014), "E98AA0", 0.006)
    o.rotation_euler.z = 0.12
    m.prism(
        "Cloth fall",
        [
            (-0.2, z + 0.085),
            (-0.27, z + 0.06),
            (-0.29, z - 0.2),
            (-0.275, z - 0.2),
            (-0.255, z + 0.045),
            (-0.2, z + 0.07),
        ],
        0.4,
        "E98AA0",
        0.005,
        -0.24,
    )
    m.anchor("needle", (-0.16, 0.05, z + 0.07))
    m.anchor("seat", (0, -0.5, 0))


def cloth_shelf(m, s):
    levels = (0.12, 0.62, 1.12, 1.62)
    rack(m, 1.45, 1.66, 0.42, levels, PAINT + s["color"], OAK, "F4E2BF")
    colors = ("E98AA0", "4C8FC4", "F7C745", "2F8F7B", "8C6A9E", "EE7B62", MILK)
    for k, z in enumerate(levels[:3]):
        if k == 1:
            for i in range(8):
                m.rod(
                    "Roll",
                    (-0.58 + (i % 4) * 0.155, -0.18, z + 0.1 + 0.145 * (i // 4)),
                    (-0.58 + (i % 4) * 0.155, 0.16, z + 0.1 + 0.145 * (i // 4)),
                    0.07,
                    colors[(i * 3) % 7],
                )
                m.rod(
                    "Core",
                    (-0.58 + (i % 4) * 0.155, -0.185, z + 0.1 + 0.145 * (i // 4)),
                    (-0.58 + (i % 4) * 0.155, -0.18, z + 0.1 + 0.145 * (i // 4)),
                    0.02,
                    DARK,
                )
            stacks = ((0.33, 5),)
        else:
            stacks = ((-0.45, 5), (0.0, 4), (0.45, 5))
        for j, (x, n) in enumerate(stacks):
            for i in range(n):
                m.box(
                    "Folded cloth",
                    (x, -0.01, z + 0.055 + i * 0.072),
                    (0.37 - 0.01 * (i % 2), 0.32, 0.066),
                    colors[(i * 2 + j * 3 + k) % 7],
                    0.022,
                )
    for i in range(3):
        garment(
            m,
            -0.42 + i * 0.42,
            -0.25 - 0.035 * (i % 2),
            2.14,
            colors[(i * 2 + 1) % 7],
            "shirt",
        )
        m.curve(
            "Hanger",
            [
                (-0.42 + i * 0.42 - 0.13, -0.25, 2.08),
                (-0.42 + i * 0.42, -0.25, 2.15),
                (-0.42 + i * 0.42 + 0.13, -0.25, 2.08),
            ],
            0.008,
            WOOD,
        )
        m.rod(
            "Hook",
            (-0.42 + i * 0.42, -0.25, 2.14),
            (-0.42 + i * 0.42, -0.25, 2.24),
            0.006,
            METAL,
        )
    m.rod("Rail", (-0.68, -0.25, 2.25), (0.68, -0.25, 2.25), 0.014, METAL)
    for i in (-1, 1):
        m.rod("Rail arm", (i * 0.66, 0.2, 2.25), (i * 0.66, -0.25, 2.25), 0.012, METAL)
        m.box(
            "Rail post",
            (i * 0.66, 0.19, 1.95),
            (0.035, 0.035, 0.62),
            PAINT + s["color"],
            0.008,
        )


def cross_mark(m, x, y, z, r, color):
    m.box("Cross", (x, y, z), (r * 2, 0.014, r * 0.66), color, 0.004)
    m.box("Cross", (x, y - 0.001, z), (r * 0.66, 0.014, r * 2), color, 0.004)


def medicine_cabinet(m, s):
    m.box("Cabinet", (0, 0, 0.36), (1.6, 0.42, 0.7), "FFFFFF", 0.018)
    for i in range(8):
        x, z = (i % 4 - 1.5) * 0.385, 0.2 + (i // 4) * 0.32
        m.box("Drawer", (x, -0.213, z), (0.36, 0.02, 0.28), "BFDCD2", 0.01)
        m.ball("Knob", (x, -0.235, z), (0.02, 0.016, 0.02), BRASS, 14)
    with m.sub((0, 0.04, 0.72)):
        levels = (0.02, 0.38, 0.74, 1.12)
        rack(m, 1.56, 1.14, 0.3, levels, "FFFFFF", "FFFFFF", "D6EBE3")
        for k, z in enumerate(levels[:3]):
            x, i = -0.7, 0
            while x < 0.62:
                c = ("4C8FC4", "2F9A7E", "EE7B62", "F7C745", "79B9DB")[(i * 2 + k) % 5]
                if (i + k) % 3 == 1:
                    for j in range(2):
                        m.cyl(
                            "Pill bottle",
                            (x + 0.045 + j * 0.1, -0.02, z + 0.1),
                            0.04,
                            0.15,
                            c,
                            0.01,
                            20,
                        )
                        m.cyl(
                            "Pill cap",
                            (x + 0.045 + j * 0.1, -0.02, z + 0.19),
                            0.042,
                            0.035,
                            "FFFFFF",
                            0.008,
                            20,
                        )
                    x += 0.22
                else:
                    w = 0.16 + 0.05 * (i % 2)
                    for j in range(2):
                        m.box(
                            "Medicine box",
                            (x + w / 2, -0.01, z + 0.06 + j * 0.088),
                            (w - 0.01, 0.17, 0.083),
                            ("FFFFFF", c)[j],
                            0.006,
                        )
                        m.box(
                            "Medicine label",
                            (x + w / 2, -0.097, z + 0.06 + j * 0.088),
                            (w * 0.6, 0.006, 0.025),
                            (c, "FFFFFF")[j],
                            0.002,
                        )
                    x += w + 0.02
                i += 1
    m.box("Header", (0, 0.03, 1.98), (1.6, 0.34, 0.22), "2F9A7E", 0.025)
    cross_mark(m, -0.55, -0.148, 1.98, 0.07, "FFFFFF")
    m.label("THUỐC", (0.1, -0.148, 1.98), 0.16, "FFFFFF")


def counter_pharmacy(m, s):
    m.box("Base", (0, 0, 0.19), (1.7, 0.5, 0.36), "FFFFFF", 0.018)
    m.box("Base band", (0, -0.252, 0.19), (1.66, 0.012, 0.1), "2F9A7E", 0.004)
    for z in (0.38, 0.62):
        m.box("Inner shelf", (0, 0.02, z), (1.6, 0.42, 0.018), STEEL, 0.004)
        for i in range(7):
            c = ("4C8FC4", "EE7B62", "2F9A7E", "F7C745")[(i + round(z * 10)) % 4]
            m.box(
                "Box",
                (-0.66 + i * 0.22, -0.04, z + 0.055),
                (0.17, 0.2, 0.09),
                ("FFFFFF", c)[i % 2],
                0.007,
            )
            m.box(
                "Box label",
                (-0.66 + i * 0.22, -0.143, z + 0.055),
                (0.11, 0.006, 0.03),
                (c, "FFFFFF")[i % 2],
                0.002,
            )
    for i in (-1, 1):
        for d in (-1, 1):
            m.box("Post", (i * 0.83, d * 0.23, 0.62), (0.03, 0.03, 0.52), STEEL, 0.006)
    m.box("Front glass", (0, -0.24, 0.62), (1.62, 0.012, 0.48), "glass", 0.002)
    m.box("Top", (0, 0, 0.89), (1.72, 0.52, 0.045), "FFFFFF", 0.014)
    z = 0.913
    m.box("Scale", (0.5, 0.02, z + 0.03), (0.24, 0.2, 0.06), PALE, 0.015)
    m.cyl("Scale plate", (0.5, 0.02, z + 0.07), 0.09, 0.014, STEEL, 0.004)
    m.box("Paper bag", (-0.5, 0.0, z + 0.11), (0.17, 0.1, 0.22), "E8D2A6", 0.012)
    cross_mark(m, -0.5, -0.054, z + 0.12, 0.045, "2F9A7E")
    pot(m, 0.08, 0.06, z, 1, 0.05)
    m.anchor("counter", (0, 0, z))
    m.anchor("staff", (0, 0.62, 0))
    m.anchor("customer", (0, -0.68, 0))


MAKE = {
    "counter_cafe": counter_cafe,
    "cashier": cashier,
    "shelf_cafe": shelf_cafe,
    "bread_rack": bread_rack,
    "kitchen_pho": kitchen_pho,
    "shelf_grocery": shelf_grocery,
    "snack_rack": snack_rack,
    "fridge": fridge,
    "mannequin": mannequin,
    "sewing_machine": sewing_machine,
    "cloth_shelf": cloth_shelf,
    "medicine_cabinet": medicine_cabinet,
    "counter_pharmacy": counter_pharmacy,
}
