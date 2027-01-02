"""Recognisable silhouettes for the Easy Viet sets, modelled as soft clay.

Each species keeps one or two large cues (tier, umbrella, whorl, paddle, frond)
and a small number of oversized details. Greens follow the café tree and the
ground cover in the street planters.
"""

from math import cos, pi, sin, tau

from flora_mesh import O, Plant, Z, polar

BARK = "A65F3E"
DARK = "7A4A38"
# Shade, body, light, highlight.
GREEN = ["2F7A5B", "3F9A58", "6DB44C", "A9CC55"]
LIME = ["4A9A52", "7DBB4B", "A3CB54", "BEDA6B"]
DEEP = ["2F7D60", "409465", "62AE67", "9ACA6A"]
AUTUMN = ["C9573A", "E8793F", "F3A347", "F9CB6B"]


def cluster(t, centre, w, h, colors, count=7, studs=6):
    """One cushion of the canopy: a body, a skirt, a cap and a few light studs."""
    t.oval(centre, w * 0.78, h * 0.86, colors[1], n=18)
    turn = t.unit(0, tau)
    for i in range(count):
        a = turn + tau * i / count
        low = i % 2
        t.oval(
            centre + polar(a, w * 0.58, h * (-0.24 if low else 0.1)),
            w * t.unit(0.4, 0.5),
            h * t.unit(0.5, 0.6),
            colors[0 if low else 1],
        )
    for i in range(3):
        a = turn + 0.6 + tau * i / 3
        t.oval(
            centre + polar(a, w * 0.34, h * 0.48),
            w * 0.45,
            h * 0.5,
            colors[2 if i else 1],
        )
    for i in range(round(studs * t.density)):
        a = turn + i * 2.399
        s = t.unit(0.1, 0.8)
        d = polar(a, w * 0.9 * cos(s), h * 0.98 * sin(s))
        t.oval(
            centre + d,
            w * t.unit(0.14, 0.21),
            h * t.unit(0.15, 0.22),
            colors[2 + i % 2],
            n=12,
        )
    return turn


def trunk(t, points, radii, wood, flare=True):
    t.tube(points, radii, wood, 14)
    if flare:
        # Rounded root toes keep the base planted without sharp buttresses.
        for i in range(5):
            a = tau * i / 5 + 0.3
            r = radii[0]
            t.tube(
                [
                    Z * r * 1.9,
                    polar(a, r * 0.95, r * 0.75),
                    polar(a, r * 1.75, r * 0.2),
                ],
                [r * 0.55, r * 0.5, r * 0.3],
                wood,
                8,
            )


def tamarind(t, v):
    r = t.radius * 0.88
    bend = polar(1.7, 0.03)
    trunk(
        t, [O, Z * 0.2 + bend, Z * 0.42, Z * 0.66], [0.046, 0.036, 0.031, 0.022], BARK
    )
    spread = [
        (polar(tau * i / 5 + 0.3, r * 0.56, 0.58 + 0.035 * (i % 2)), 0.5)
        for i in range(5)
    ]
    for p, _ in spread:
        t.tube([Z * 0.36, p * 0.5 + Z * 0.22, p], [0.022, 0.018, 0.012], BARK, 8)
    for p, w in spread:
        cluster(t, p, r * w, r * 0.38, LIME, 6, 5)
    cluster(t, Z * 0.72, r * 0.72, r * 0.52, LIME, 7, 8)
    cluster(t, polar(0.8, r * 0.16, 0.87), r * 0.44, r * 0.34, LIME, 6, 5)
    # Compound leaf sprigs: chunky paired leaflets at the rim.
    for i in range(round(9 * t.density)):
        a = tau * i / round(9 * t.density) + 0.15
        base = polar(a, r * 0.82, 0.55 + 0.07 * (i % 3))
        step = polar(a, 0.024, -0.007)
        t.tube([base - step * 1.5, base + step * 4.4], [0.005, 0.004], LIME[0], 6)
        for m in range(4):
            for s in (-1, 1):
                t.pad(
                    base + step * (m + 0.4),
                    polar(a + s * 1.15, 0.042, 0.004),
                    0.0125,
                    LIME[2 if m % 2 else 1],
                    bend=0.12,
                    thick=0.5,
                    n=8,
                    rows=5,
                )
    for i in range((3, 0, 11)[v]):
        a = i * 2.399 + 0.4
        p = polar(a, r * t.unit(0.55, 0.88), 0.5 - 0.02 * (i % 2))
        t.tube(
            [
                p + Z * 0.035,
                p - Z * 0.02,
                p + polar(a, 0.022, -0.068),
                p + polar(a, 0.055, -0.088),
            ],
            [0.009, 0.0165, 0.0165, 0.009],
            "B06A35",
            9,
            "Fruit",
        )


def almond(t, v):
    r = t.radius
    leaves = AUTUMN if v == 2 else GREEN
    trunk(
        t,
        [O, Z * 0.3 + polar(0.5, 0.012), Z * 0.6, Z * 0.93],
        [0.044, 0.034, 0.028, 0.014],
        BARK,
    )
    for level, (z, f) in enumerate([(0.53, 1), (0.73, 0.78), (0.9, 0.5)]):
        count = (6, 5, 4)[level]
        for i in range(count):
            a = tau * i / count + level * 0.55
            edge = polar(a, r * f * 0.63, z)
            t.tube(
                [Z * (z - 0.075), edge * 0.55 + Z * (z * 0.45 - 0.035), edge],
                [0.016, 0.013, 0.01],
                BARK,
                8,
            )
            w = r * f * 0.45
            t.oval(edge, w, w * 0.34, leaves[1 if i % 2 else 0], n=18)
            t.oval(
                edge + polar(a, w * 0.1, w * 0.17),
                w * 0.74,
                w * 0.28,
                leaves[2 if i % 2 else 1],
            )
        t.oval(Z * (z + 0.015), r * f * 0.5, r * f * 0.19, leaves[2], n=18)
        # Large obovate leaves lie outwards on each tier.
        big = round((11 - 2 * level) * t.density)
        for i in range(big):
            a = tau * i / big + level * 0.4
            c = leaves[1 + (i + level) % 3]
            t.pad(
                polar(a, r * f * 0.66, z + r * f * 0.13),
                polar(a, r * 0.37, 0.012),
                r * 0.118,
                c,
                bend=0.34,
                thick=0.32,
                tip=0.64,
            )
        for i in range(4 - level):
            a = i * tau / (4 - level) + 0.9 + level
            t.pad(
                polar(a, r * f * 0.22, z + r * f * 0.19),
                polar(a, r * 0.31, 0.02),
                r * 0.105,
                leaves[3 if i % 2 else 2],
                bend=0.25,
                tip=0.64,
            )


def flame(t, v):
    r = t.radius
    lean = polar(0.6, 0.03)
    trunk(
        t,
        [O, Z * 0.2 + lean, Z * 0.42 + lean * 0.3, Z * 0.56],
        [0.045, 0.035, 0.031, 0.026],
        BARK,
    )
    rim = []
    for i in range(6):
        a = tau * i / 6 + 0.2
        p = polar(a, r * 0.62, 0.765 + 0.02 * (i % 2))
        rim.append((a, p))
        t.tube([Z * 0.46, polar(a, r * 0.25, 0.64), p], [0.022, 0.017, 0.012], BARK, 9)
    for _, p in rim:
        cluster(t, p, r * 0.4, 0.078, GREEN, 6, 3)
    cluster(t, Z * 0.865, r * 0.62, 0.095, GREEN, 7, 4)
    reds = ("F2553C", "FF7A45", "E8432F")
    amount = (26, 46, 0)[v]
    for i in range(amount):
        # Bloom clusters sit on the crown, never as loose petals below it.
        f = (i + 0.5) / amount
        a = i * 2.399
        d = r * 0.97 * f**0.5
        z = 0.95 - 0.13 * f**1.5
        p = polar(a, d, z)
        c = reds[i % 3]
        if i % 2:
            t.flower(p, r * 0.135, c, axis=polar(a, 0.5 * f, 1), heart="FFD35C")
        else:
            for j in range(3):
                t.oval(
                    p + polar(a + j * 2.1, r * 0.05),
                    r * 0.07,
                    r * 0.063,
                    c,
                    "Bloom",
                    10,
                )
    if not amount:
        for i in range(6):
            a = i * tau / 6 + 0.5
            p = polar(a, r * 0.6, 0.7)
            t.tube(
                [p, p + polar(a, 0.02, -0.06), p + polar(a, 0.012, -0.12)],
                [0.008, 0.012, 0.008],
                "7A5A34",
                8,
                "Fruit",
            )


def milkwood(t, v):
    r = t.radius
    trunk(
        t,
        [O, Z * 0.3 + polar(2, 0.008), Z * 0.65, Z * 0.95],
        [0.036, 0.029, 0.023, 0.012],
        DARK,
    )
    # Dense, egg-shaped crown. Tiers overlap so it never reads as a conifer.
    tiers = [(0.5, 0.84), (0.62, 1), (0.755, 0.93), (0.875, 0.66)]
    for level, (z, f) in enumerate(tiers):
        count = (5, 6, 5, 4)[level]
        for i in range(count):
            a = tau * i / count + level * 0.62
            p = polar(a, r * f * 0.54, z + 0.012 * (i % 2))
            t.tube([Z * (z - 0.06), p], [0.011, 0.008], DARK, 8)
            w = r * f * 0.5
            t.oval(p, w, w * 0.72, DEEP[(i + level) % 2], n=18)
            t.oval(
                p + polar(a + 0.5, w * 0.25, w * 0.4),
                w * 0.62,
                w * 0.46,
                DEEP[1 + i % 2],
            )
            # A whorl of five blunt leaves tops each cushion.
            for j in range(5):
                b = tau * j / 5 + a
                t.pad(
                    p + polar(a, w * 0.5, w * 0.6),
                    polar(b, w * 0.66, w * 0.1),
                    w * 0.17,
                    DEEP[2 + j % 2],
                    bend=0.3,
                    tip=0.62,
                    n=8,
                    rows=5,
                )
            for j in range((0, 1 + i % 2, 3)[v]):
                # Round umbels of cream florets, scattered over each cushion.
                b = a + (0.75, -0.8, 0.05)[j]
                s = (0.35, 0.1, 0.8)[j]
                q = p + polar(b, w * 0.95 * cos(s), w * 0.76 * sin(s) + w * 0.08)
                for k in range(6):
                    d = polar(k * tau / 5, r * 0.062) if k < 5 else Z * r * 0.035
                    t.oval(
                        q + d,
                        r * 0.049,
                        r * 0.045,
                        "FFF3DA" if k % 2 else "F7E5A8",
                        "Bloom",
                        10,
                    )
        t.oval(Z * z, r * f * 0.6, r * f * 0.42, DEEP[1], n=18)
    t.oval(Z * 0.945, r * 0.42, r * 0.33, DEEP[1], n=18)
    t.oval(polar(1, r * 0.1, 0.975), r * 0.27, r * 0.22, DEEP[2])


def shrub(t, v):
    """Bougainvillea: arching clay cushions under groups of three round bracts."""
    bright, soft = [("E0407C", "FF86A9"), ("F2683F", "FFA670"), ("FFC2D6", "FFF1E6")][v]
    r = t.radius
    trunk(
        t,
        [O, polar(0.5, 0.05, 0.16), polar(0.2, 0.01, 0.3), polar(1, 0.03, 0.5)],
        [0.05, 0.043, 0.037, 0.026],
        DARK,
        False,
    )
    pads = []
    for i in range(6):
        a = tau * i / 6 + 0.35
        p = polar(a, r * 0.6, 0.47 + 0.1 * (i % 2))
        t.tube(
            [Z * 0.24 + polar(0.3, 0.02), p * 0.55 + Z * 0.17, p],
            [0.03, 0.023, 0.015],
            DARK,
            9,
        )
        pads.append((p, r * 0.4, r * 0.34))
    pads.append((polar(0.4, r * 0.1, 0.7), r * 0.55, r * 0.42))
    pads.append((polar(2.2, r * 0.22, 0.86), r * 0.36, r * 0.28))
    for p, w, h in pads:
        cluster(t, p, w, h, GREEN, 6, 2)
    for k, (p, w, h) in enumerate(pads):
        count = round((7 if k < 6 else 9) * t.density)
        for i in range(count):
            f = (i + 0.5) / count
            a = i * 2.399 + k
            # Keep blossoms on the outer, sunlit half of each cushion.
            rise = 0.95 - 1.15 * f
            d = polar(a, w * 1.02 * max(0.3, 1 - rise * rise) ** 0.5, h * 1.02 * rise)
            c = bright if (i + k) % 3 else soft
            t.flower(
                p + d, r * 0.15, c, 3, axis=d.normalized() + Z * 0.4, heart="FFF0C0"
            )
        for i in range(3):
            a = i * 2.1 + k * 0.7
            t.pad(
                p + polar(a, w * 0.85, -h * 0.25),
                polar(a, r * 0.24, -0.01),
                r * 0.075,
                GREEN[2 + i % 2],
                bend=0.25,
                n=8,
                rows=5,
            )


def blossom(t, k, v):
    """Tết apricot and peach: a stout curved trunk, round five-petal flowers."""
    mai = k == "mai"
    palette = (
        [("FFC627", "FFDD5C")] * 3
        if mai
        else [("FFB3C2", "FFD9D9"), ("E2507B", "FF86A0"), ("F584A4", "FFC0CD")]
    )[v]
    heart = "E8893A" if mai else "FFE08A"
    r = t.radius
    lean = polar(0.3, 0.13 if (not mai and v == 2) else 0.05)
    spine = [
        O,
        Z * 0.13 - lean * 0.5,
        Z * 0.28 + lean * 0.5,
        Z * 0.45 + lean * 1.1,
        Z * 0.68 + lean * 0.6,
        Z * 0.86 + lean * 0.9,
    ]
    trunk(t, spine, [0.05, 0.043, 0.036, 0.028, 0.019, 0.011], DARK)
    limbs = [
        (spine[2], 0, 0.5),
        (spine[2], 2.2, 0.56),
        (spine[2], 4.2, 0.52),
        (spine[3], 1.1, 0.7),
        (spine[3], 3.2, 0.74),
        (spine[3], 5.3, 0.69),
        (spine[4], 0.3, 0.9),
        (spine[4], 2.5, 0.93),
    ]
    for i, (base, a, z) in enumerate(limbs):
        f = 1 - 0.55 * i / len(limbs)
        end = polar(a, r * f, z) + lean * 0.6
        mid = base.lerp(end, 0.55) + Z * -0.04 + polar(a + 1.5, 0.025)
        t.tube([base, mid, end], [0.022, 0.016, 0.009], DARK, 9)
        # Twigs turn upwards and carry the flowers in round bunches.
        for j, (at, turn) in enumerate(
            [(mid, -0.9), (mid.lerp(end, 0.5), 0.8), (end, 0)]
        ):
            tip = at + polar(a + turn, 0.065, 0.085 if j < 2 else 0.05)
            t.tube([at, tip], [0.01, 0.006], DARK, 7)
            count = round((4 if j == 2 else 3) * t.density)
            for h in range(count):
                b = h * tau / count + i
                q = tip + polar(b, 0.045, 0.02 + 0.016 * (h % 2))
                c = palette[(h + j) % 2]
                if v == 0 and h == 0:
                    t.oval(q, 0.021, 0.026, c, "Bloom", 10)
                else:
                    t.flower(
                        q, t.unit(0.058, 0.069), c, axis=polar(b, 0.7, 0.9), heart=heart
                    )
            for h in range(3 if v == 2 and mai else 1):
                b = a + turn + 2.2 + h * 1.7
                t.pad(
                    tip - Z * 0.012,
                    polar(b, 0.075, 0.035),
                    0.019,
                    LIME[1 + h % 2],
                    bend=0.2,
                    n=8,
                    rows=5,
                )


def banana(t, v):
    r = t.radius

    def plant(base, size, count, turn, fruit):
        top = base + Z * 0.56 * size
        t.tube(
            [base, base + Z * 0.28 * size, top],
            [0.062 * size, 0.05 * size, 0.036 * size],
            "9CC157",
            14,
        )
        for i in range(3):
            # Overlapping sheaths wrap the stem.
            a = turn + i * 2.1
            t.tube(
                [
                    base + polar(a, 0.016 * size),
                    base + polar(a, 0.021 * size, 0.2 * size),
                    base + polar(a, 0.012 * size, (0.4 + 0.05 * i) * size),
                ],
                [0.053 * size, 0.041 * size, 0.022 * size],
                ("7FB04C", "B7D06B", "8DB950")[i],
                12,
            )
        for i in range(count):
            a = turn + i * 2.399
            f = i / max(1, count - 1)
            d = polar(a, r * size * (1 - 0.68 * f * f), (0.13 + 0.3 * f * f) * size)
            stalk = top + d * 0.2 + Z * 0.05 * size
            t.tube(
                [top - Z * 0.03 * size, stalk], [0.02 * size, 0.014 * size], LIME[2], 9
            )
            c = (GREEN[1], GREEN[2], LIME[1], LIME[2])[i % 4]
            drop = 0.58 - 0.45 * f
            t.pad(
                stalk,
                d * 1.02,
                0.112 * size * t.density**0.3,
                c,
                bend=drop,
                thick=0.17,
                tip=0.5,
                n=12,
                rows=10,
            )
            n = d.normalized()
            up = n.cross(Z.cross(n).normalized())
            t.tube(
                [
                    stalk
                    + d * 1.02 * q
                    - up * (d.length * 1.02 * drop * q * q - 0.014 * size)
                    for q in (0.02, 0.3, 0.6, 0.88)
                ],
                [0.011 * size, 0.009 * size, 0.007 * size, 0.004 * size],
                LIME[3],
                7,
                "Veins",
            )
        if fruit:
            a = turn - 1.2
            hook = top + polar(a, 0.15, -0.02)
            t.tube(
                [top, top + polar(a, 0.09, 0.07), hook, hook - Z * 0.25],
                [0.02, 0.019, 0.016, 0.012],
                LIME[1],
                9,
            )
            for row in range(3):
                for i in range(6):
                    b = i * tau / 6 + row * 0.5
                    p = hook - Z * (0.035 + 0.058 * row)
                    t.tube(
                        [p, p + polar(b, 0.045, -0.006), p + polar(b, 0.062, 0.034)],
                        [0.012, 0.0185, 0.011],
                        "F2CF4A" if (i + row) % 3 else "C9D14F",
                        8,
                        "Fruit",
                    )
            t.oval(hook - Z * 0.285, 0.036, 0.06, "9B3F66", "Fruit", 14)
            t.oval(hook - Z * 0.262, 0.03, 0.045, "C25C80", "Fruit", 12)

    plant(O, 1, round(9 * t.density), 0.2, v > 0)
    if v == 2:
        plant(polar(2.5, 0.2), 0.62, 5, 1.1, False)
        plant(polar(5.2, 0.19), 0.45, 4, 2.4, False)


def coconut(t, v):
    r = t.radius * 0.84
    lean = polar(0.4, (0.04, 0.2, 0.1)[v])
    top = 0.8
    thick = (1.3, 0.92, 0.84)[v]
    line = [Z * (top * i / 8) + lean * (i / 8) ** 1.7 for i in range(9)]
    size = [(0.043 if i == 0 else 0.033 - i * 0.0014) * thick for i in range(9)]
    t.tube(line, size, "B98258", 14)
    for i in range(1, 8):
        w = size[i] * 1.07
        d = (line[i + 1] - line[i - 1]).normalized()
        t.tube([line[i] - d * 0.004, line[i] + d * 0.004], [w, w], "9A6646", 14)
    crown = line[-1]
    t.oval(crown + Z * 0.008, 0.04 * thick, 0.045 * thick, LIME[1])
    for j in range(5):
        a = j * tau / 5 + 0.3
        t.oval(
            crown + polar(a, 0.05, -0.045),
            0.036,
            0.04,
            ("7FB04C", "C9CF58")[j % 2],
            "Fruit",
            14,
        )
    count = round(8 * t.density)
    for i in range(count):
        a = i * tau / count + 0.3 * v
        f = i % 2
        reach = r * (0.97 - 0.2 * f)
        rise, fall = (0.5, 0.4) if f else (0.3, 0.44)

        def spine(q, a=a, reach=reach, rise=rise, fall=fall):
            return crown + polar(
                a, reach * q, reach * (1.5 * rise * q - 1.9 * fall * q * q) + 0.02
            )

        c = (GREEN[1], LIME[1], GREEN[2], LIME[2])[(i + i // 4) % 4]
        t.tube(
            [spine(j / 5) for j in range(6)],
            [0.0135, 0.0125, 0.011, 0.009, 0.007, 0.005],
            LIME[2],
            8,
        )
        pairs = 9
        for j in range(pairs):
            q = 0.16 + 0.8 * j / (pairs - 1)
            p = spine(q)
            along = (spine(min(1, q + 0.04)) - spine(q - 0.04)).normalized()
            span = r * (0.19 + 0.21 * sin(pi * min(1, q * 0.95 + 0.12)))
            for s in (-1, 1):
                out = along.cross(Z).normalized() * s
                t.pad(
                    p,
                    (out * 0.8 + along * 0.62 - Z * 0.24).normalized() * span,
                    reach * 0.047,
                    c,
                    bend=0.24,
                    thick=0.34,
                    tip=0.45,
                    n=8,
                    rows=5,
                )
        t.pad(
            spine(0.97),
            (spine(1) - spine(0.9)).normalized() * r * 0.2,
            reach * 0.045,
            c,
            bend=0.1,
            n=8,
            rows=5,
        )


def bamboo(t, v):
    count = 5 + 2 * v
    for i in range(count):
        a = i * 2.399
        h = (1, 0.82, 0.92, 0.72, 0.88, 0.78, 0.96, 0.68, 0.84)[i]
        d = polar(a, t.radius * (0.3 + 0.55 * (i / count) ** 0.5))
        line = [d * (0.45 + 0.75 * (j / 7) ** 1.6) + Z * (j * h / 7) for j in range(8)]
        c = (LIME[1], GREEN[2], LIME[2])[i % 3]
        t.tube(line, [0.0185 - j * 0.0013 for j in range(8)], c, 12)
        for j in range(1, 7):
            w = 0.0212 - j * 0.0013
            t.tube([line[j] - Z * 0.003, line[j] + Z * 0.003], [w, w], LIME[3], 12)
        for j in range(3, 8):
            # Fans of blunt leaves, alternating around the cane.
            b = a + j * 2.2 + i
            p = line[j]
            tip = p + polar(b, 0.062, 0.03)
            t.tube([p, tip], [0.007, 0.005], LIME[1], 7)
            for l in range(round(5 * t.density)):
                e = b + (l - 2) * 0.55
                t.pad(
                    tip,
                    polar(e, 0.102 - 0.012 * abs(l - 2), -0.02 - 0.012 * (l % 2)),
                    0.0165,
                    (GREEN[1], GREEN[2], LIME[1], LIME[2])[(l + j) % 4],
                    bend=0.3,
                    thick=0.36,
                    tip=0.4,
                    n=8,
                    rows=6,
                )
    for i in range(6):
        t.oval(
            polar(i * tau / 6, t.radius * 0.5, 0.02), 0.05, 0.035, GREEN[i % 3], n=12
        )


def pothos(t, v):
    colors = LIME if v == 1 else GREEN
    count = round(15 * t.density)
    for i in range(count):
        a = i * 2.399
        f = i / count
        pos = polar(a, t.radius * (0.72 - 0.58 * f), 0.3 + f * 0.6)
        t.tube(
            [O + polar(a, 0.03), pos * 0.45 + Z * 0.1, pos],
            [0.02, 0.017, 0.013],
            LIME[1],
            8,
        )
        size = 0.42 - 0.1 * f
        t.heart(
            pos,
            polar(a, size, 0.42 * f - 0.16),
            size * 0.47,
            colors[1 + i % 3],
            LIME[3],
        )


def specimen(key, index, variant):
    _, _, radius, density = variant
    t = Plant(f"{key}.{index}", radius, density)
    make = {
        "me": tamarind,
        "bang": almond,
        "phuong": flame,
        "sua": milkwood,
        "giay": shrub,
        "chuoi": banana,
        "dua": coconut,
        "tre": bamboo,
        "trau_ba": pothos,
    }.get(key)
    if make:
        make(t, index)
    elif key in ("mai", "dao"):
        blossom(t, key, index)
    else:
        raise ValueError(key)
    return t
