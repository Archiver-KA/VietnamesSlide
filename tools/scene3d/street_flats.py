"""Removable street flats for sightline checks. Origin at the facade centre."""

from math import cos, pi, sin

from street_parts import BRASS, INK, MILK, text


def flat(m, style, w):
    wall, wood, cloth, name, roof = [
        ("79BDAE", "25666A", "DD583A", "TẠP HÓA", 5.6),
        ("FFC462", "346B58", "1B887A", "CÀ PHÊ", 6.08),
        ("F29B78", "823B32", "DC553C", "BÁNH MÌ", 4.98),
    ][style]
    glass = "365660"
    b = m.box
    b("Backdrop", (0, 2, roof / 2), (w, 4, roof), wall, 0.045)
    b("Plinth", (0, -0.02, 0.27), (w, 0.105, 0.54), wood, 0.018)
    b("Front", (0, -0.07, 1.14), (w - 0.59, 0.15, 2.28), wood)
    b("Recess", (0, -0.157, 1.122), (w - 0.79, 0.039, 2.19), glass)
    for side in (-1, 1):
        x = side * (w / 2 - 0.168)
        b("Pillar", (x, -0.079, 1.52), (0.21, 0.18, 3.04), wall)
        b("Foot", (x, -0.099, 0.285), (0.26, 0.2, 0.57), MILK)
        b("Cap", (x, -0.12, 2.9), (0.28, 0.22, 0.15), MILK)
    if style == 0:
        for i in range(21):
            b(
                "Roller",
                (0, -0.192, 0.07 + i * 0.104),
                (w - 0.78, 0.058, 0.102),
                "457F75",
            )
    else:
        for i in range(5):
            x = (w - 0.8) * (i / 4 - 0.5)
            b("Frame", (x, -0.198, 1.12), (0.058, 0.056, 2.18), "924A2C")
        for z in (0.49, 1.8):
            b("Rail", (0, -0.198, z), (w - 0.8, 0.061, 0.066), "A35C35")
        for x in (-0.15, 0.15):
            b("Pull", (x, -0.233, 1.06), (0.029, 0.048, 0.31), BRASS)
    b("Fascia", (0, -0.168, 2.768), (w - 0.54, 0.24, 0.59), wood, 0.04)
    text(m, name, (0, -0.301, 2.759), 0.488, MILK)
    for i in range(13):
        x = (w - 0.14) * ((i + 0.5) / 13 - 0.5)
        color = cloth if i % 2 == 0 else MILK
        b(
            "Canopy", (x, -0.67, 2.355), ((w - 0.14) / 13, 1.113, 0.062), color, 0.009
        ).rotation_euler.x = 0.175
        b("Valance", (x, -1.215, 2.17), ((w - 0.14) / 13, 0.064, 0.223), color, 0.023)
    b("Lintel", (0, -0.099, 3.12), (w, 0.3, 0.115), MILK)
    b("Cornice", (0, -0.037, roof - 0.09), (w, 0.24, 0.143), MILK)
    for side in (-1, 1):
        x = side * (w * 0.212)
        h = roof - 3.83
        z = 3.42 + h / 2
        b("Trim", (x, -0.084, z), (w * 0.337, 0.14, h + 0.12), MILK)
        b("Window", (x, -0.164, z), (w * 0.31, 0.079, h), wood)
        for i in (-1, 1):
            u = x + i * w * 0.071
            b("Louvre", (u, -0.212, z), (w * 0.127, 0.038, h - 0.12), glass)
            for j in range(10):
                b(
                    "Slat",
                    (u, -0.236, z + (j - 4.5) * (h - 0.13) / 10),
                    (w * 0.125, 0.045, (h - 0.13) * 0.078),
                    wood,
                )
        b("Sill", (x, -0.189, z - h / 2), (w * 0.379, 0.32, 0.087), MILK)
    b("Balcony", (0, -0.326, 3.22), (w - 0.24, 0.79, 0.136), wall)
    for i in range(15):
        x = (i / 14 - 0.5) * (w - 0.32)
        b("Picket", (x, -0.663, 3.635), (0.037, 0.038, 0.753), wood)
    for z in (3.42, 4):
        b("Rail", (0, -0.663, z), (w - 0.26, 0.057, 0.054), wood)
        for s in (-1, 1):
            b("Rail", (s * (w / 2 - 0.16), -0.33, z), (0.04, 0.66, 0.057), wood)
    if style != 2:
        for side in (-1, 1):
            u = side * w * 0.265
            b("Flower box", (u, -0.756, 3.878), (0.889, 0.242, 0.223), "B14A27", 0.031)
            b("Box lip", (u, -0.756, 3.986), (0.929, 0.27, 0.07), "ED8654")
            for i in range(9):
                a = i * 2.13
                m.ball(
                    "Leaf",
                    (
                        u + (i - 4) * 0.099,
                        -0.801 + 0.066 * cos(a),
                        4.035 + 0.063 * sin(a),
                    ),
                    (0.136, 0.128, 0.128),
                    ("397650", "7EB949", "5A9D3C")[i % 3],
                    12,
                )
                m.ball(
                    "Flower",
                    (
                        u + (i - 4) * 0.093,
                        -0.868 + 0.059 * sin(a),
                        4.134 + 0.062 * sin(a),
                    ),
                    (0.062, 0.06, 0.071),
                    ("F94861", "FFD044", "FF996A")[i % 3],
                    12,
                )
    if style == 1:
        for side in (-1, 1):
            x = side * 1.485
            m.rod("Bracket", (x, -0.46, 2.33), (x, -0.46, 1.94), 0.017, wood)
            m.lathe(
                "Shade",
                (x, -0.46, 1.92),
                [(-0.06, 0.139), (-0.03, 0.139), (0.07, 0.052)],
                BRASS,
            )
            m.ball("Bulb", (x, -0.46, 1.859), (0.086, 0.086, 0.084), MILK)
    b("Roof", (0, 2, roof), (w, 4, 0.12), MILK)
    for y in (0.09, 3.91):
        b("Parapet", (0, y, roof + 0.147), (w, 0.18, 0.295), wall)
    for s in (-1, 1):
        b("Parapet", (s * (w / 2 - 0.09), 2, roof + 0.147), (0.18, 3.64, 0.295), wall)
    if style == 1:
        for x in (-0.96, -0.33):
            for y in (2.2, 3.36):
                b("Leg", (x, y, roof + 0.36), (0.06, 0.06, 0.69), INK)
        b("Tank stand", (-0.645, 2.78, roof + 0.68), (0.84, 1.39, 0.11), INK)
        m.rod(
            "Tank",
            (-0.645, 2.11, roof + 1.09),
            (-0.645, 3.45, roof + 1.09),
            0.41,
            "B7CBD0",
        )
        for i in range(5):
            hoop = m.ring("Strap", (0, 0, 0), 0.412, 0.023, "769092")
            hoop.location = (-0.645, 2.19 + i * 0.287, roof + 1.09)
            hoop.rotation_euler.x = pi / 2
    else:
        for i in range(2):
            x = 0.68 - i * 0.8
            b("AC", (x, 2.89, roof + 0.36), (0.72, 0.424, 0.576), "E4DCC8")
            m.rod("Fan", (x, 2.67, roof + 0.36), (x, 2.64, roof + 0.36), 0.22, "536668")
            for j in range(7):
                b(
                    "Grille",
                    (x, 2.61, roof + 0.36 + (j - 3) * 0.055),
                    (0.44, 0.025, 0.018),
                    MILK,
                )
    if style == 2:
        for y in (1, 2.57):
            b("Side shutter", (w / 2, y, 3.976), (0.144, 1, 1.215), MILK)
            for j in range(10):
                b(
                    "Slat",
                    (w / 2 + 0.084, y, 3.49 + 0.11 * j),
                    (0.07, 0.86, 0.092),
                    wood,
                )
