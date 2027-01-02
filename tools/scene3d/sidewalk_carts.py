"""Vendor carts. Every cart rolls along X and serves customers on its -Y side."""

from math import cos, pi, sin

import sidewalk_goods as goods
from kit import BRASS, DARK, INK, METAL, MILK, OAK, PALE, RED, STEEL, WOOD


def chassis(m, spec, *, wheel=0.25, front=None):
    """Box body, counter, two spoked wheels, a prop leg and the push handle."""
    w, d, h = spec["size"]
    c, t = spec["color"], spec["trim"]
    low = 0.24
    m.box(
        "Body",
        (0, 0, (h - 0.04 + low) / 2),
        (w - 0.06, d - 0.06, h - 0.04 - low),
        c,
        0.03,
    )
    m.box("Counter", (0, 0, h - 0.02), (w, d, 0.04), PALE, 0.014)
    m.box("Plinth", (0, 0, low), (w - 0.1, d - 0.1, 0.05), INK, 0.014)
    panel = h - low - 0.17
    m.box(
        "Front panel",
        (0, -d / 2 + 0.027, low + 0.07 + panel / 2),
        (w - 0.2, 0.02, panel),
        front or t,
        0.008,
    )
    for s in (-1, 1):
        with m.sub((-w * 0.27, s * (d / 2 + 0.01), wheel), pi / 2):
            m.wheel("Wheel", (0, 0, 0), wheel, 0.05, spokes=10)
    m.rod(
        "Axle",
        (-w * 0.27, -d / 2 - 0.01, wheel),
        (-w * 0.27, d / 2 + 0.01, wheel),
        0.014,
        METAL,
    )
    for s in (-1, 1):
        m.taper(
            "Leg",
            (w * 0.36, s * d * 0.32, low),
            (w * 0.38, s * d * 0.34, 0),
            (0.045, 0.045),
            (0.035, 0.035),
            INK,
        )
        m.curve(
            "Handle arm",
            [
                (w / 2 - 0.05, s * d * 0.32, h - 0.12),
                (w / 2 + 0.1, s * d * 0.32, h - 0.08),
                (w / 2 + 0.2, s * d * 0.32, h + 0.0),
            ],
            0.014,
            METAL,
        )
    m.rod("Handle", (w / 2 + 0.2, -d * 0.35, h), (w / 2 + 0.2, d * 0.35, h), 0.019, INK)
    m.anchor("handle", (w / 2 + 0.2, 0, h))
    m.anchor("counter", (0, 0, h))
    m.anchor("vendor", (0, d / 2 + 0.38, 0))
    m.anchor("customer", (0, -d / 2 - 0.55, 0), pi)


def roof(m, spec, z=2.0, over=0.16, drop=0.16):
    """A rolled, striped canopy on four posts with the sign on its front edge."""
    w, d, h = spec["size"]
    front = -d / 2 - over - 0.08
    for i in (-1, 1):
        for j in (-1, 1):
            y = j * (d / 2 - 0.045)
            under = (
                z + 0.02 - (drop + 0.02) * (y + d / 4) / (front + d / 4)
                if j < 0
                else z + 0.01
            )
            m.rod(
                "Post",
                (i * (w / 2 - 0.045), y, h),
                (i * (w / 2 - 0.045), y, under - 0.03),
                0.015,
                METAL,
            )
    n = 9
    span = w + over * 2
    top = [
        (front, z - drop),
        (-d / 4, z + 0.02),
        (0, z + 0.06),
        (d / 4, z + 0.05),
        (d / 2 + over, z - 0.02),
    ]
    for i in range(n):
        outline = top + [(y, zz - 0.028) for y, zz in reversed(top)]
        x = -span / 2 + span * (i + 0.5) / n
        c = (spec["color"], spec["trim"])[i % 2]
        m.prism("Canopy", outline, span / n + 0.001, c, 0.005, x)
        m.box(
            "Valance",
            (x, top[0][0] + 0.006, top[0][1] - 0.06),
            (span / n - 0.004, 0.018, 0.11),
            c,
            0.008,
        )


def sign(m, spec, at, width, height=0.19, ground=None, ink=None):
    x, y, z = at
    m.box("Sign", (x, y, z), (width, 0.032, height), ground or spec["trim"], 0.014)
    m.box(
        "Sign border",
        (x, y + 0.006, z),
        (width + 0.035, 0.03, height + 0.035),
        ink or spec["color"],
        0.016,
    )
    size = min(height * 0.62, width / len(spec["sign"]) * 1.38)
    m.label(spec["sign"], (x, y - 0.02, z), size, ink or spec["color"])


def case(m, x, y, z, w, d, h):
    """A framed glass display that stays open on the vendor side."""
    for i in (-1, 1):
        for j in (-1, 1):
            m.box(
                "Case post",
                (x + i * (w / 2 - 0.01), y + j * (d / 2 - 0.01), z + h / 2),
                (0.02, 0.02, h),
                STEEL,
                0.005,
            )
        m.box(
            "Case side",
            (x + i * (w / 2 - 0.01), y, z + h / 2),
            (0.006, d - 0.04, h - 0.03),
            "glass",
            0.001,
        )
    m.box(
        "Case front",
        (x, y - d / 2 + 0.01, z + h / 2),
        (w - 0.04, 0.006, h - 0.03),
        "glass",
        0.001,
    )
    m.box("Case top", (x, y, z + h + 0.01), (w + 0.02, d + 0.02, 0.024), STEEL, 0.008)


def banh_mi(m, spec):
    _, d, h = spec["size"]
    chassis(m, spec)
    roof(m, spec)
    sign(m, spec, (0.14, -d / 2 + 0.005, 0.63), 0.86, 0.24)
    case(m, -0.24, -0.06, h, 0.78, 0.44, 0.42)
    m.box("Shelf", (-0.24, -0.06, h + 0.2), (0.74, 0.4, 0.014), STEEL, 0.004)
    for i in range(7):
        goods.loaf(
            m, (-0.53 + i * 0.097, -0.08, h + 0.005), pi / 2 + 0.1 * (-1) ** i, 0.26
        )
    for i in range(6):
        goods.loaf(
            m, (-0.48 + i * 0.097, -0.08, h + 0.21), pi / 2 - 0.12 * (-1) ** i, 0.26
        )
    for i in range(3):
        goods.loaf(m, (-0.42 + i * 0.17, -0.05, h + 0.455), 0.35 - i * 0.2, 0.24)
    with m.sub((0.38, -0.12, h)):
        goods.cutting_board(m)
    with m.sub((0.38, -0.14, h + 0.04), 0.15):
        goods.banh_mi(m)
    with m.sub((0.32, 0.2, h), 0.2):
        goods.spice_set(m)


def ca_phe(m, spec):
    w, d, h = spec["size"]
    chassis(m, spec)
    roof(m, spec)
    sign(m, spec, (0.14, -d / 2 + 0.005, 0.63), 0.82, 0.25)
    # A step shelf keeps the brewing row readable from the street.
    m.box("Shelf", (-0.1, 0.12, h + 0.09), (0.95, 0.2, 0.18), OAK, 0.012)
    for i in range(4):
        with m.sub((-0.47 + i * 0.17, 0.11, h + 0.18), scale=1.15):
            goods.phin(m)
    for i in range(3):
        with m.sub((0.2 + i * 0.1, 0.12, h + 0.18), i, 1.05):
            goods.condensed_milk(m)
    for i in range(3):
        with m.sub((-0.46 + i * 0.13, -0.16, h), i * 1.3, 1.12):
            goods.coffee_glass(m)
    with m.sub((0.05, -0.14, h), 0.1, 1.05):
        goods.kettle(m)
    for i in range(3):
        for k in range(3 - i % 2):
            m.lathe(
                "Cup",
                (0.32 + i * 0.1, -0.12, h + k * 0.045),
                [
                    (0, 0.032),
                    (0.006, 0.034),
                    (0.085, 0.041),
                    (0.085, 0.037),
                    (0.01, 0.029),
                ],
                MILK,
                20,
            )
    with m.sub((-w / 2 - 0.3, -0.02, 0), pi / 2, 0.78):
        goods.ice_box(m)


def nuoc_mia(m, spec):
    w, d, h = spec["size"]
    chassis(m, spec)
    sign(m, spec, (0.14, -d / 2 + 0.005, 0.60), 0.88, 0.23)
    # Roller press with its iconic flywheel.
    m.box("Press base", (-0.12, 0.02, h + 0.05), (0.5, 0.36, 0.1), STEEL, 0.02)
    for s in (-1, 1):
        m.box(
            "Cheek",
            (-0.12 + s * 0.17, 0.02, h + 0.27),
            (0.05, 0.3, 0.36),
            spec["color"],
            0.02,
        )
        m.cyl("Bolt", (-0.12 + s * 0.17, 0.02, h + 0.47), 0.018, 0.05, BRASS, 0.005, 16)
    for y, z in ((-0.045, 0.2), (0.085, 0.2), (0.02, 0.325)):
        m.rod("Roller", (-0.27, y, h + z), (0.03, y, h + z), 0.062, PALE)
        for i in range(5):
            m.hoop("Groove", (-0.22 + i * 0.05, y, h + z), 0.0625, 0.003, METAL, "X")
    m.rod("Drive", (0.03, 0.02, h + 0.325), (0.2, 0.02, h + 0.325), 0.018, METAL)
    m.wheel(
        "Flywheel",
        (0.2, 0.02, h + 0.325),
        0.25,
        0.04,
        spokes=6,
        tyre=RED,
        rim=RED,
        hub=BRASS,
    )
    m.rod("Crank", (0.22, 0.02, h + 0.53), (0.32, 0.02, h + 0.53), 0.016, INK)
    m.anchor("crank", (0.3, 0.02, h + 0.53))
    for i, y in enumerate((-0.02, 0.02, 0.05)):
        m.rod(
            "Fed cane",
            (-0.72, y, h + 0.3 + 0.02 * i),
            (-0.12, y, h + 0.262),
            0.017,
            ("C2A04A", "B9973F", "9C8A45")[i],
        )
    m.box("Chute", (-0.12, -0.2, h + 0.06), (0.26, 0.1, 0.022), STEEL, 0.006)
    for i in range(3):
        with m.sub((-0.48 + i * 0.1, -0.24, h), i):
            goods.tumbler(m, 0.038, 0.12, [("D9DE7C", 0.095)])
            m.rod("Straw", (-0.01, 0, 0.03), (0.022, 0.008, 0.17), 0.0042, RED)
    with m.sub((0.47, -0.12, h), scale=0.8):
        goods.lime_dish(m)
    # Spare canes stand in a bucket at the handle-free end.
    m.lathe(
        "Cane bucket",
        (-w / 2 - 0.16, 0.05, 0),
        [(0, 0.115), (0.3, 0.145), (0.3, 0.13), (0.02, 0.105)],
        "3C7FB8",
        28,
    )
    with m.sub((-w / 2 - 0.16, 0.05, 0.015)):
        goods.sugarcane(m)
    m.cyl("Pole", (0.52, 0.18, (h + 2.3) / 2), 0.02, 2.3 - h, METAL, 0.004)
    with m.sub((0.52, 0.18, 0), 0.2):
        goods.canopy(m, 1.05, 2.3, 0.34, (spec["color"], MILK))


def hu_tieu(m, spec):
    _, d, h = spec["size"]
    chassis(m, spec, front=OAK)
    roof(m, {**spec, "color": "3C7FB8", "trim": "FFF4CC"}, 1.98)
    sign(m, spec, (0.14, -d / 2 + 0.005, 0.57), 0.83, 0.22, MILK, RED)
    with m.sub((-0.5, 0.02, h - 0.1), scale=0.98):
        goods.stockpot(m)
    m.hoop("Pot collar", (-0.5, 0.02, h + 0.003), 0.176, 0.014, METAL)
    case(m, 0.22, 0.06, h, 0.86, 0.36, 0.4)
    m.box("Shelf", (0.22, 0.06, h + 0.19), (0.82, 0.32, 0.014), STEEL, 0.004)
    for i in range(5):
        m.ball(
            "Noodle nest",
            (-0.1 + i * 0.16, 0.03, h + 0.04),
            (0.066, 0.075, 0.038),
            "FFF3DC",
            16,
        )
        for k in range(3):
            m.hoop(
                "Strand",
                (-0.1 + i * 0.16, 0.03, h + 0.055 + 0.008 * k),
                0.046 - 0.012 * k,
                0.005,
                "F4E0B4",
            )
    with m.sub((0.02, 0.04, h + 0.2), scale=0.95):
        goods.herbs(m)
    for i in range(4):
        m.ball(
            "Meat",
            (0.28 + 0.08 * i, 0.03, h + 0.235),
            (0.036, 0.1, 0.034),
            ("C96F4A", "F08E86")[i % 2],
            16,
        )
    for i in range(2):
        for k in range(4):
            with m.sub((0.02 + i * 0.22, 0.06, h + 0.425 + k * 0.026)):
                goods.bowl(m, band=(RED, "3C7FB8")[i])
    with m.sub((-0.13, -0.25, h), 0.2, 0.9):
        goods.hu_tieu_bowl(m)
    with m.sub((0.2, -0.24, h), 0, 0.9):
        goods.chopstick_box(m)
    with m.sub((0.5, -0.24, h), 0, 0.95):
        goods.spice_set(m)
    m.ball("Lamp", (-0.5, -0.1, 1.72), (0.055, 0.055, 0.065), "FFD98A", 18)
    m.rod("Lamp cord", (-0.5, -0.1, 1.78), (-0.5, -0.1, 1.98), 0.006, INK)


def trai_cay(m, spec):
    w, d, h = spec["size"]
    chassis(m, spec, front=MILK)
    sign(m, spec, (0.14, -d / 2 + 0.005, 0.57), 0.84, 0.22, "5FA55A", MILK)
    for s in (-1, 1):
        m.box(
            "Tray edge",
            (0, s * (d / 2 - 0.015), h + 0.03),
            (w, 0.03, 0.07),
            STEEL,
            0.01,
        )
        m.box(
            "Tray edge",
            (s * (w / 2 - 0.015), 0, h + 0.03),
            (0.03, d, 0.07),
            STEEL,
            0.01,
        )
    with m.sub((-0.47, -0.1, h), 0.3, 0.92):
        goods.mango_basket(m)
    with m.sub((-0.06, -0.13, h), 0, 0.92):
        goods.dragon_fruit(m)
    for i in range(3):
        with m.sub((-0.53 + i * 0.17, 0.2, h), i):
            goods.pineapple(m)
    with m.sub((0.2, 0.18, h), 0, 0.95):
        goods.watermelon(m)
    with m.sub((0.5, -0.02, h), 0.2, 1.05):
        goods.banana_bunch(m)
    for i in range(7):
        a = i * 2.399
        m.ball(
            "Orange",
            (
                0.3 + 0.045 * i**0.5 * cos(a),
                -0.2 + 0.045 * i**0.5 * sin(a),
                h + (0.085 if i == 0 else 0.04),
            ),
            (0.04, 0.04, 0.038),
            "F58B3B",
            16,
        )
    m.cyl("Pole", (0.56, 0.22, (h + 2.3) / 2), 0.02, 2.3 - h, METAL, 0.004)
    with m.sub((0.56, 0.22, 0), 0.2):
        goods.canopy(m, 1.1, 2.3, 0.34, (spec["color"], MILK))


def ganh(m, spec):
    reach, top = 0.5, 0.8
    for s in (-1, 1):
        x = s * reach
        with m.sub((x, 0, 0.03)):
            goods.weave(m, 0.2, 0.27, 0.14)
        m.hoop("Frame foot", (x, 0, 0.015), 0.2, 0.014, WOOD)
        for i in range(4):
            a = i * pi / 2 + pi / 4
            m.curve(
                "Frame",
                [
                    (x + 0.2 * cos(a), 0.2 * sin(a), 0.02),
                    (x + 0.285 * cos(a), 0.285 * sin(a), 0.2),
                    (x + 0.15 * cos(a), 0.15 * sin(a), 0.52),
                    (x, 0, top - 0.02),
                ],
                0.0085,
                WOOD,
            )
        m.ball("Knot", (x, 0, top - 0.02), (0.03, 0.03, 0.026), OAK, 14)
    m.curve(
        "Shoulder pole",
        [
            (-reach - 0.18, 0, top - 0.035),
            (-reach, 0, top + 0.02),
            (0, 0, top + 0.075),
            (reach, 0, top + 0.02),
            (reach + 0.18, 0, top - 0.035),
        ],
        0.021,
        DARK,
        [0.7, 1, 1.2, 1, 0.7],
    )
    for i in range(9):
        a = i * 2.399
        r = 0.06 * i**0.5
        m.ball(
            "Orange",
            (-reach + r * cos(a), r * sin(a), 0.2 + (0.05 if i < 3 else 0)),
            (0.05, 0.05, 0.047),
            ("F58B3B", "F6A13C")[i % 2],
            16,
        )
    with m.sub((reach - 0.03, 0.0, 0.14), 0.4, 1.0):
        goods.banana_bunch(m)
    for i in range(4):
        m.ball(
            "Mango",
            (reach + 0.13 * cos(i * 0.8 - 1), 0.13 * sin(i * 0.8 - 1) + 0.02, 0.185),
            (0.052, 0.042, 0.04),
            "C9CB52",
            16,
        )
    with m.sub((0, -0.1, 0.012), 0, 0.98):
        goods.non_la(m)
    m.anchor("shoulder", (0, 0, top + 0.1))
    m.anchor("basket_left", (-reach, 0, 0.17))
    m.anchor("basket_right", (reach, 0, 0.17))


MAKE = {
    "cart_banh_mi": banh_mi,
    "cart_ca_phe": ca_phe,
    "cart_nuoc_mia": nuoc_mia,
    "cart_hu_tieu": hu_tieu,
    "cart_trai_cay": trai_cay,
    "ganh": ganh,
}
