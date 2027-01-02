"""Low plastic, folding and wooden furniture. Seat and table tops are metric."""

from kit import DARK, INK, METAL, STEEL


def legs(m, w, d, top, color, *, splay=0.035, size=(0.052, 0.036), inset=0.045):
    for i in (-1, 1):
        for j in (-1, 1):
            x, y = i * (w / 2 - inset), j * (d / 2 - inset)
            m.taper(
                "Leg",
                (x, y, top),
                (x + i * splay, y + j * splay, 0),
                (size[0], size[0]),
                (size[1], size[1]),
                color,
            )


def stool(m, spec):
    w, d, h = spec["seat"]
    c = spec["color"]
    m.box("Seat", (0, 0, h - 0.019), (w, d, 0.038), c, 0.018)
    m.box("Skirt", (0, 0, h - 0.058), (w - 0.035, d - 0.035, 0.05), c, 0.016)
    legs(m, w, d, h - 0.05, c)
    # Hand slot and a shallow moulded border.
    m.box("Slot", (0, 0, h - 0.0015), (0.11, 0.028, 0.004), INK, 0.001)
    for s in (-1, 1):
        m.box(
            "Moulding",
            (0, s * (d / 2 - 0.05), h - 0.001),
            (w - 0.13, 0.008, 0.004),
            c,
            0.001,
        )
    z = h * 0.42
    for s in (-1, 1):
        m.box("Brace", (0, s * (d / 2 - 0.032), z), (w - 0.055, 0.016, 0.03), c, 0.006)
        m.box("Brace", (s * (w / 2 - 0.032), 0, z), (0.016, d - 0.055, 0.03), c, 0.006)
    m.anchor("seat", (0, 0, h))


def chair(m, spec):
    w, d, h = spec["seat"]
    c = spec["color"]
    back = spec["back"]
    m.box("Seat", (0, 0, h - 0.019), (w, d, 0.038), c, 0.018)
    m.box("Skirt", (0, 0, h - 0.055), (w - 0.04, d - 0.04, 0.045), c, 0.016)
    legs(m, w, d, h - 0.045, c)
    lean = 0.055
    y = d / 2 - 0.02
    for s in (-1, 1):
        m.taper(
            "Post",
            (s * (w / 2 - 0.045), y + lean, back - 0.04),
            (s * (w / 2 - 0.03), y, h - 0.02),
            (0.038, 0.032),
            (0.046, 0.036),
            c,
        )
    for i in range(3):
        m.taper(
            "Slat",
            ((i - 1) * 0.085, y + lean, back - 0.07),
            ((i - 1) * 0.08, y, h),
            (0.05, 0.016),
            (0.05, 0.016),
            c,
            0.005,
        )
    m.box("Top rail", (0, y + lean, back - 0.038), (w - 0.05, 0.036, 0.076), c, 0.017)
    m.anchor("seat", (0, 0, h))


def wooden(m, spec):
    w, d, h = spec["seat"]
    c = spec["color"]
    n = 3
    for i in range(n):
        m.box(
            "Plank",
            (0, (i - 1) * d / n, h - 0.017),
            (w, d / n - 0.008, 0.034),
            c,
            0.009,
        )
    for s in (-1, 1):
        m.box(
            "Cleat",
            (s * (w / 2 - 0.06), 0, h - 0.046),
            (0.035, d - 0.05, 0.026),
            DARK,
            0.006,
        )
        for j in (-1, 1):
            m.taper(
                "Leg",
                (s * (w / 2 - 0.06), j * (d / 2 - 0.045), h - 0.05),
                (s * (w / 2 - 0.03), j * (d / 2 - 0.025), 0),
                (0.044, 0.044),
                (0.034, 0.034),
                DARK,
                0.007,
            )
    m.box("Stretcher", (0, 0, h * 0.4), (w - 0.09, 0.026, 0.028), DARK, 0.007)
    if "back" in spec:
        b = spec["back"]
        y = d / 2 - 0.02
        for s in (-1, 1):
            m.taper(
                "Post",
                (s * (w / 2 - 0.045), y + 0.06, b),
                (s * (w / 2 - 0.045), y, h - 0.04),
                (0.036, 0.03),
                (0.042, 0.034),
                DARK,
                0.008,
            )
        for k in range(2):
            z = b - 0.055 - k * 0.12
            m.box(
                "Back slat",
                (0, y + 0.06 * (z - h) / (b - h) - 0.012, z),
                (w - 0.035, 0.022, 0.075),
                c,
                0.01,
            )
    m.anchor("seat", (0, 0, h))


def lounger(m, spec):
    w, d, h = spec["seat"]
    c = spec["color"]
    b = spec["back"]
    x = w / 2 - 0.018
    for s in (-1, 1):
        m.rod(
            "Cross frame",
            (s * x, -d / 2, h - 0.016),
            (s * x, d / 2 + 0.06, 0.016),
            0.014,
            DARK,
        )
        m.rod(
            "Back frame",
            (s * (x - 0.03), -d / 2 + 0.03, 0.016),
            (s * (x - 0.03), d / 2 + 0.15, b),
            0.014,
            DARK,
        )
        m.rod(
            "Seat rail",
            (s * x, -d / 2, h - 0.016),
            (s * x, d / 2, h - 0.016),
            0.014,
            DARK,
        )
        m.rod(
            "Pivot",
            (s * (x - 0.045), 0.02, h * 0.45),
            (s * (x + 0.016), 0.02, h * 0.45),
            0.011,
            METAL,
        )
    for y, z in ((-d / 2 + 0.03, 0.016), (d / 2 + 0.06, 0.016), (d / 2 + 0.15, b)):
        m.rod("Cross bar", (-x, y, z), (x, y, z), 0.013, DARK)
    m.box("Canvas seat", (0, 0, h - 0.009), (w - 0.06, d, 0.018), c, 0.008)
    # Two stitched stripes keep the fabric readable from the overview camera.
    for s in (-1, 1):
        m.box(
            "Stripe", (s * 0.1, 0, h - 0.0015), (0.05, d - 0.01, 0.005), "FFF4CC", 0.002
        )
    for color, dx, wide, lift in (
        (c, 0, w - 0.1, 0),
        ("FFF4CC", -0.1, 0.05, 0.004),
        ("FFF4CC", 0.1, 0.05, 0.004),
    ):
        o = m.box(
            "Canvas back",
            (dx, d / 2 + 0.06 - lift, (h + b) / 2),
            (wide, 0.016, b - h + 0.02),
            color,
            0.007,
        )
        o.rotation_euler.x = -0.36
    m.anchor("seat", (0, 0, h))


def bench(m, spec):
    w, d, h = spec["seat"]
    c = spec["color"]
    for s in (-1, 1):
        m.box("Plank", (0, s * d / 4, h - 0.02), (w, d / 2 - 0.008, 0.04), c, 0.011)
        m.box(
            "Cleat",
            (s * (w / 2 - 0.14), 0, h - 0.055),
            (0.05, d - 0.03, 0.032),
            DARK,
            0.008,
        )
        for j in (-1, 1):
            m.taper(
                "Leg",
                (s * (w / 2 - 0.14), j * 0.08, h - 0.06),
                (s * (w / 2 - 0.1), j * 0.13, 0),
                (0.052, 0.046),
                (0.042, 0.04),
                DARK,
            )
    m.box("Stretcher", (0, 0, h * 0.36), (w - 0.26, 0.032, 0.04), DARK, 0.009)
    for i, x in enumerate((-0.3, 0.3)):
        m.anchor("seat" if i == 0 else "seat2", (x, 0, h))


def table(m, spec):
    w, d, h = spec["top"]
    c = spec["color"]
    m.box("Top", (0, 0, h - 0.016), (w, d, 0.032), c, 0.015)
    m.box("Lip", (0, 0, h - 0.042), (w - 0.04, d - 0.04, 0.032), c, 0.013)
    legs(m, w, d, h - 0.045, c, splay=0.03, size=(0.06, 0.042), inset=0.06)
    for s in (-1, 1):
        m.box(
            "Moulding",
            (0, s * (d / 2 - 0.045), h - 0.0005),
            (w - 0.13, 0.007, 0.003),
            c,
            0.001,
        )
        m.box(
            "Moulding",
            (s * (w / 2 - 0.045), 0, h - 0.0005),
            (0.007, d - 0.13, 0.003),
            c,
            0.001,
        )
    m.anchor("surface", (0, 0, h))


def folding(m, spec):
    w, d, h = spec["top"]
    c = spec["color"]
    if w == d:
        m.cyl("Top", (0, 0, h - 0.011), w / 2, 0.022, c, 0.009, 48)
        m.hoop("Rolled edge", (0, 0, h - 0.014), w / 2 - 0.004, 0.011, STEEL)
    else:
        m.box("Top", (0, 0, h - 0.011), (w, d, 0.022), c, 0.01)
        for s in (-1, 1):
            m.rod(
                "Rolled edge",
                (-w / 2 + 0.01, s * (d / 2 - 0.004), h - 0.016),
                (w / 2 - 0.01, s * (d / 2 - 0.004), h - 0.016),
                0.011,
                STEEL,
            )
    x, y = w / 2 - 0.13, d / 2 - 0.05
    for s in (-1, 1):
        for t in (-1, 1):
            m.rod(
                "Cross leg",
                (s * x + 0.014 * t, t * y, 0.014),
                (s * x + 0.014 * t, -t * y, h - 0.03),
                0.013,
                STEEL,
            )
            m.ball(
                "Foot", (s * x + 0.014 * t, t * y, 0.017), (0.02, 0.02, 0.017), INK, 10
            )
        m.rod("Pivot", (s * x - 0.03, 0, h / 2), (s * x + 0.03, 0, h / 2), 0.011, METAL)
    for t in (-1, 1):
        m.rod(
            "Spreader",
            (-x, t * y * 0.72, h * 0.16),
            (x, t * y * 0.72, h * 0.16),
            0.01,
            STEEL,
        )
    m.anchor("surface", (0, 0, h))


def coc(m, spec):
    w, d, h = spec["top"]
    c = spec["color"]
    for i in range(4):
        m.box(
            "Plank",
            (0, (i - 1.5) * d / 4, h - 0.016),
            (w, d / 4 - 0.008, 0.032),
            (c, "D39459")[i % 2],
            0.009,
        )
    for s in (-1, 1):
        m.box("Cleat", (s * (w / 2 - 0.09), 0, h - 0.046), (0.05, d - 0.06, 0.03), DARK)
        m.box(
            "Rail",
            (0, s * (d / 2 - 0.07), h * 0.3),
            (w - 0.14, 0.026, 0.034),
            DARK,
            0.008,
        )
        for j in (-1, 1):
            m.taper(
                "Leg",
                (s * (w / 2 - 0.09), j * (d / 2 - 0.07), h - 0.05),
                (s * (w / 2 - 0.06), j * (d / 2 - 0.05), 0),
                (0.05, 0.05),
                (0.04, 0.04),
                DARK,
            )
    m.anchor("surface", (0, 0, h))


MAKE = {
    "stool_red": stool,
    "stool_blue": stool,
    "stool_tall": stool,
    "chair_red": chair,
    "chair_green": chair,
    "stool_wood": wooden,
    "chair_wood": wooden,
    "lounger": lounger,
    "bench_wood": bench,
    "table_red": table,
    "table_blue": table,
    "table_inox": folding,
    "table_coc": coc,
    "table_round": folding,
}
