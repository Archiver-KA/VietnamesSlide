"""Recognisable silhouettes and seasonal details for the Easy Viet miniature sets."""

from math import sin, tau

from flora_mesh import O, Plant, Z, polar

BARK = "804934"
DARK = "533730"
GREEN = ["176453", "2A834F", "58A33F", "95C84A"]
LIME = ["23664B", "429845", "84B840", "C2D94E"]


def crown(t, p, w, h, colors):
    t.oval(p, w * 0.79, h * 0.92, colors[1])
    for i in range(7):
        a = tau * i / 7
        u = t.unit(-0.33, 0.36)
        tip = p + polar(a, w * 0.57, h * u)
        t.oval(tip, w * t.unit(0.38, 0.57), h * 0.63, colors[1 if u < 0 else 2])
    for i in range(4):
        t.oval(
            p + polar(i * 1.57, w * 0.34, h * 0.56),
            w * 0.43,
            h * 0.55,
            colors[2 + i % 2],
        )


def street_tree(t, k, variant):
    b = k == "bang"
    umbrella = k == "phuong"
    leaves = LIME if k == "me" else GREEN
    if b and variant == 2:
        leaves = ["AC4535", "DF6A36", "EBA636", "FFD773"]
    if k == "sua":
        leaves = ["124C41", "186D50", "398155", "77AA50"]
    wood = "885037" if b else "6B4335"
    r = t.radius
    count = 3 if b else (4 if k == "sua" else 2)
    start = 0.62 if umbrella else (0.55 if k == "me" else 0.49)
    trunk = [O, Z * 0.21, polar(1.7, 0.019, 0.43), Z * start, Z * 0.91]
    t.tube(trunk, [0.038, 0.029, 0.025, 0.021, 0.008], wood, 11)
    for i in range(5):
        d = polar(tau * i / 5, 0.07)
        t.tube(
            [Z * 0.108, d * 0.57 + Z * 0.021, d + Z * 0.005],
            [0.016, 0.018, 0.004],
            wood,
        )
    if k == "me":
        crown(t, Z * 0.769, r * 0.485, 0.169, leaves)
    for level in range(count):
        f = level / (count - 1)
        base = Z * (start + f * (0.88 - start))
        number = (4 if b else 3) if k in ("sua", "bang") else 5 - level * 2
        for j in range(number):
            a = j * tau / number + level * 1.92 + t.unit(-0.28, 0.28)
            d = polar(a, r * (1 - 0.53 * f) * t.unit(0.57, 0.76))
            lift = (0.07 + 0.01 * f) if b else 0.148
            edge = base + d + Z * t.unit(lift * 0.8, lift * 1.2)
            mid = base + d * 0.53 + Z * lift * 0.39
            t.tube([base, mid, edge], [0.015, 0.011, 0.004], wood)
            width = r * (0.38 if b else 0.46) * (1 - 0.2 * f) * t.density**0.35
            h = width * (0.43 if b or umbrella else 0.87)
            crown(t, edge, width, h, leaves)
            for s in (-1, 1):
                twig = edge + polar(a + s * 1.38, width * 0.59, -h * 0.32)
                t.tube([mid, twig], [0.007, 0.002], wood, 5)
            for i in range(round(21 * t.density)):
                u = i * 2.399 + t.unit(-0.3, 0.3)
                p = edge + polar(u, width * t.unit(0.63, 0.92), h * t.unit(-0.4, 0.45))
                t.leaf(
                    p,
                    polar(u, width * 0.39, h * t.unit(-0.46, 0.78)),
                    width * (0.158 if b else 0.096),
                    t.r.choice(leaves[1:]),
                )
            if k == "me":
                for i in range(4):
                    p = edge + polar(i * 1.57, width * 0.81, 0)
                    end = p + polar(i * 1.57, 0.073, -0.035)
                    t.tube([p, end], [0.002, 0.001], leaves[1], 4)
                    for m in range(5):
                        for s in (-1, 1):
                            t.leaf(
                                p.lerp(end, m * 0.2),
                                polar(i * 1.57 + s * 1.14, 0.022, 0.005),
                                0.007,
                                leaves[2 + m % 2],
                            )
                for i in range((1, 0, 5)[variant]):
                    p = edge + polar(a + t.unit(-1, 1), width * 0.75, -h * 0.49)
                    t.tube(
                        [
                            p,
                            p - Z * 0.047,
                            p + polar(a, 0.016, -0.063),
                            p + polar(a, 0.031, -0.057),
                        ],
                        [0.003, 0.009, 0.008, 0.004],
                        "B96931",
                        6,
                        "Fruit",
                    )
            if umbrella or k == "sua":
                n = (15, 29, 0)[variant] if umbrella else (0, 6, 15)[variant]
                for i in range(n):
                    u = i * 2.399
                    p = edge + polar(
                        u, width * t.unit(0.13, 0.92), h * t.unit(0.71, 1.06)
                    )
                    t.flower(
                        p,
                        width * t.unit(0.18, 0.305),
                        t.r.choice(["ED3821", "FF5624", "FF892A"])
                        if umbrella
                        else "FFF3D6",
                    )
    crown(t, Z * 0.926, r * 0.31, 0.084, leaves)


def blossom(t, k, v):
    bush = k == "giay"
    palette = {
        "giay": [["D72563", "FE5393"], ["EF4922", "FF9351"], ["FFB4D1", "FFF0E4"]],
        "mai": [["FFC31D", "FFDB38"]] * 3,
        "dao": [["FFBCC6", "FFE1D2"], ["D53163", "FF6390"], ["ED6297", "FFB6C3"]],
    }[k][v]
    lean = polar(0.3, 0.145 if (k == "dao" and v == 2) else 0.048)
    t.tube(
        [
            O,
            Z * 0.12,
            Z * 0.215 - lean * 0.35,
            Z * 0.32 + lean * 0.17,
            Z * 0.466 + lean,
            Z * 0.67 + lean * 0.6,
            Z * 0.88 + lean * 0.92,
        ],
        [0.035, 0.031, 0.027, 0.023, 0.017, 0.012, 0.003],
        DARK,
        9,
    )
    for i in range(11):
        f = i / 11
        a = 2.398 * i
        base = Z * 0.32 + lean * 0.17 if i < 6 else Z * 0.466 + lean
        end = polar(a, t.radius * (1 - 0.5 * f), 0.49 + f * 0.54) + lean
        mid = base.lerp(end, 0.56) + polar(a + 0.76, 0.047, -0.064)
        t.tube([base, mid, end], [0.016, 0.009, 0.002], BARK)
        for j in range(3):
            p = mid.lerp(end, 0.33 * j)
            u = a + (j - 1) * 1.58
            tip = p + polar(u, t.unit(0.062, 0.14), t.unit(0.074, 0.17))
            t.tube([p, tip], [0.006, 0.0017], BARK, 5)
            if bush:
                t.oval(tip, 0.097, 0.087, GREEN[1 + i % 2])
            for h in range(round(t.density * (9 if bush else (3 if v != 2 else 5)))):
                angle = h * 2.399
                t.leaf(
                    tip if bush else p.lerp(tip, h / 6),
                    polar(angle, 0.117 if bush else 0.077, t.unit(-0.032, 0.087)),
                    0.044 if bush else 0.018,
                    t.r.choice(GREEN[1:]),
                )
            for h in range(round((5 if bush else 3) * t.density)):
                pos = (
                    tip + polar(h * 2.399, 0.077, t.unit(0.012, 0.079))
                    if bush
                    else p.lerp(tip, (h + 1) / 4)
                )
                if not bush and v == 0 and h == 0:
                    t.oval(pos, 0.016, 0.023, palette[0], "Bloom", 6)
                else:
                    t.flower(
                        pos,
                        t.unit(0.052, 0.084) if bush else t.unit(0.044, 0.067),
                        palette[h % 2],
                        3 if bush else 5,
                    )


def palm(t, k, v):
    coconut = k == "dua"
    lean = polar(0.4, (0.042, 0.233, 0.106)[v] if coconut else 0.023)
    top = 0.83 if coconut else 0.59
    trunk = [Z * (top * i / 10) + lean * (i / 10) ** 1.6 for i in range(11)]
    t.tube(
        trunk,
        [0.038 - i * 0.00185 if coconut else 0.046 - i * 0.0027 for i in range(11)],
        "AC7651" if coconut else "77AB43",
        10,
    )
    if coconut:
        for i in range(1, 10):
            w = 0.039 - i * 0.00185
            t.tube([trunk[i] - Z * 0.004, trunk[i] + Z * 0.004], [w, w], "805134", 9)
        for j in range(6):
            t.oval(
                trunk[-1] + polar(j * tau / 6, 0.048, -0.042 + 0.015 * (j % 2)),
                0.033,
                0.043,
                "649933" if j % 2 else "AEC443",
                "Fruit",
            )
    count = round(10 * t.density)
    for i in range(count):
        f = i / count
        u = i * 2.399 + v * 0.41
        d = polar(u, t.radius * (1 - 0.47 * f * f))

        def axis(q, d=d, f=f):
            return (
                trunk[-1]
                + d * q
                + Z * (q * (0.48 + 0.41 * f) - q * q * (0.69 - 0.18 * f))
            )

        t.tube(
            [axis(j / 8) for j in range(9)],
            [0.011 - 0.0012 * j for j in range(9)],
            LIME[2],
            6,
        )
        count_leaf = 14 if coconut else 10
        for s in (-1, 1):
            for j in range(count_leaf):
                q = 0.092 + 0.89 * j / count_leaf
                w = (0.038 + 0.097 * sin(q * 2.87)) * (0.77 if coconut else 1)
                across = polar(u + s * 1.51, w, -w * 0.55) + d * 0.13
                p = axis(q)
                if coconut:
                    t.leaf(p, across, 0.018, GREEN[1 + (i + j // 6) % 3])
                else:
                    other = axis(q + 0.89 / count_leaf)
                    shape = [
                        p,
                        other,
                        other + across * 0.6 + Z * 0.012,
                        other + across * 0.92,
                        p + across * 0.97,
                        p + across * 0.6 + Z * 0.012,
                    ]
                    faces = [(0, 1, 2, 5), (5, 2, 3, 4)]
                    t.patch(
                        "Leaves",
                        LIME[1 + i % 3],
                        shape,
                        faces if s == 1 else [tuple(reversed(x)) for x in faces],
                    )
    if not coconut and v:
        hook = trunk[-1] + polar(-1.4, 0.148, -0.104)
        t.tube(
            [trunk[-1], hook + Z * 0.085, hook - Z * 0.217],
            [0.019, 0.016, 0.009],
            LIME[1],
        )
        for i in range(4):
            for a in range(8):
                p = hook - Z * 0.043 * i
                t.tube(
                    [
                        p,
                        p + polar(a * 0.785, 0.057, -0.012),
                        p + polar(a * 0.785, 0.074, 0.026),
                    ],
                    [0.012, 0.019, 0.009],
                    "A7BF3F" if i % 2 else "C8CF40",
                    6,
                    "Fruit",
                )
        t.oval(hook - Z * 0.234, 0.041, 0.067, "97335A", "Fruit")
    if not coconut and v == 2:
        for s in (-1, 1):
            p = polar(s * 1.45, 0.159, 0.37)
            t.tube([O, p], [0.038, 0.019], GREEN[2])
            for j in range(6):
                t.leaf(p, polar(j * 0.961, 0.245, 0.19 * j / 5), 0.063, LIME[j % 4])


def bamboo(t, v):
    for i in range(5 + 2 * v):
        a = i * 2.399
        h = t.unit(0.68, 1)
        d = polar(a, t.radius * t.unit(0.36, 0.77))
        points = [
            d * (0.36 + 0.64 * (j / 9) ** 1.4) + Z * (j * h / 9) for j in range(10)
        ]
        t.tube(points, [0.012 - j * 0.00073 for j in range(10)], LIME[i % 2 + 1], 8)
        for j, p in enumerate(points[1:], 1):
            w = 0.014 - j * 0.00073
            t.tube([p - Z * 0.003, p + Z * 0.003], [w, w], "AAC347", 8)
            if j >= 4:
                u = a + j * 2.4
                tip = p + polar(u, 0.09, 0.062)
                t.tube([p, tip], [0.003, 0.001], LIME[1], 4)
                for l in range(7):
                    t.leaf(
                        p.lerp(tip, 0.45 + l * 0.089),
                        polar(
                            u + (l - 3) * 0.48,
                            t.unit(0.056, 0.103),
                            t.unit(-0.09, 0.025),
                        ),
                        0.012,
                        t.r.choice(GREEN),
                    )


def pothos(t, v):
    for i in range(round(22 * t.density)):
        u = i * 2.399
        f = i / (22 * t.density)
        pos = polar(u, t.radius * (0.8 - 0.69 * f), 0.34 + f * 0.61)
        t.tube([O, pos * 0.52 + Z * 0.077, pos], [0.021, 0.014, 0.008], GREEN[1], 5)
        ray = polar(u, 0.32, 0.54 * f - 0.29)
        t.leaf(pos, ray, 0.165, (LIME if v == 1 else GREEN)[1 + i % 3], heart=True)
        t.tube(
            [pos, pos + ray * 0.46 + Z * 0.036, pos + ray * 0.92 - Z * 0.03],
            [0.009, 0.006, 0.002],
            "D3D950",
            4,
        )


def specimen(key, index, variant):
    _, _, radius, density = variant
    t = Plant(f"{key}.{index}", radius, density)
    if key in ("me", "bang", "phuong", "sua"):
        street_tree(t, key, index)
    elif key in ("mai", "dao", "giay"):
        blossom(t, key, index)
    elif key in ("chuoi", "dua"):
        palm(t, key, index)
    elif key == "tre":
        bamboo(t, index)
    elif key == "trau_ba":
        pothos(t, index)
    else:
        raise ValueError(key)
    return t
