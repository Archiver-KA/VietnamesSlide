"""Metric street components. A road or paving tile uses its southwest corner."""

from math import cos, pi, sin
from pathlib import Path

import bpy
from studio import link

INK = "2D414C"
TEAL = "136361"
BRASS = "E99C43"
MILK = "FFF4CC"
RED = "DC4836"
METAL = "75878C"
KERB = "C6BAA2"
ROAD = "495665"
RISE = 0.15


def slab(m, label, xy, bottom, top, color, bevel=0.01):
    """Extrude a counterclockwise polygon. Top may slope."""
    n = len(xy)
    levels = top if isinstance(top, list) else [top] * n
    verts = [(x, y, bottom) for x, y in xy] + [
        (x, y, z) for (x, y), z in zip(xy, levels, strict=True)
    ]
    faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [
        (i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)
    ]
    o = m.mesh(label, verts, faces, (0, 0, 0), color, False)
    if bevel:
        mod = o.modifiers.new("Rounded edge", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        o.modifiers.new("Normals", "WEIGHTED_NORMAL")


def text(m, value, at, size, color):
    # Keep diacritics intact. Convert only the sign face to a mesh for portability.
    font = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    data = bpy.data.curves.new(value, "FONT")
    data.font = bpy.data.fonts.load(str(font), check_existing=True)
    data.body = value
    data.align_x = "CENTER"
    data.align_y = "CENTER"
    data.size = size
    data.extrude = 0.004
    data.resolution_u = 5
    obj = link(m.group, value, data, at)
    obj.rotation_euler.x = pi / 2
    bpy.context.view_layer.update()
    mesh = bpy.data.meshes.new_from_object(
        obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    )
    bpy.data.objects.remove(obj, do_unlink=True)
    face = m.finish(link(m.group, value, mesh, at), color)
    face.rotation_euler.x = pi / 2


def paving(m, warm):
    m.box("Mortar", (0.5, 0.5, 0.057), (1, 1, 0.174), "AB9583", 0)
    colors = ("D29978", "DDA880", "D7A27E") if warm else ("E7C599", "EBCFA7", "E6C29B")
    for i in range(2):
        for j in range(2):
            m.box(
                "Paver",
                (0.25 + i * 0.5, 0.25 + j * 0.5, 0.139),
                (0.495, 0.495, 0.022),
                colors[i + j],
                0.006,
            )


def corner(m, right):
    # One quarter arc tangent to the front curb and the return down the alley.
    points = [
        (cos(pi * (i / 16 - 0.5)), 1 + sin(pi * (i / 16 - 0.5))) for i in range(9)
    ]
    if right:
        points = [(1 - x, y) for x, y in reversed(points)]
    slab(m, "Radius", points + ([(1, 1)] if right else [(0, 1)]), -0.03, RISE, KERB)


def ramp(m):
    slab(
        m,
        "Apron",
        [(0, 0), (1, 0), (1, 1), (0, 1)],
        -0.04,
        [0.01, 0.01, RISE, RISE],
        KERB,
    )
    for j in range(4):
        y = 0.32 + 0.095 * j
        m.box(
            "Grip", (0.5, y, 0.013 + 0.14 * y), (0.92, 0.039, 0.01), BRASS, 0.004
        ).rotation_euler.x = 0.1391


def drain(m):
    m.box("Frame", (0, 0, 0.004), (0.72, 0.35, 0.014), METAL)
    m.box("Sump", (0, 0, 0.012), (0.668, 0.304, 0.005), INK)
    for i in range(13):
        m.box("Grid", (-0.30 + i * 0.05, 0, 0.016), (0.024, 0.302, 0.01), METAL)


def manhole(m):
    m.cyl("Cover", (0, 0, 0.005), 0.368, 0.016, INK)
    m.ring("Rim", (0, 0, 0.014), 0.33, 0.012, METAL)
    for i in range(-3, 4):
        x = i * 0.08
        m.box(
            "Rib", (x, 0, 0.017), (0.031, 2 * (0.29**2 - x**2) ** 0.5, 0.009), "60717B"
        )


def zebra(m):
    for i in range(8):
        m.box(
            "Stripe", (0, (i - 3.5) * 0.68, 0.003), (2.12, 0.36, 0.006), "FFF4DA", 0.002
        )


def pole(m):
    m.lathe("Concrete", (0, 0, 0), [(0, 0.15), (6.25, 0.096)], "A29888")
    for z in (4.5, 5.7):
        m.box("Crossarm", (0, 0, z), (0.105, 1.23, 0.1), INK)
        for y in (-0.48, 0, 0.48):
            for i in range(3):
                m.cyl(
                    "Insulator",
                    (0, y, z + 0.09 + 0.05 * i),
                    0.071 if i != 1 else 0.046,
                    0.05,
                    "458C90",
                )
    for i in range(4):
        m.cyl("Safety", (0, 0, 0.2 + i * 0.22), 0.155, 0.22, BRASS if i % 2 else INK)
    m.box("Junction", (0, -0.165, 3.5), (0.34, 0.19, 0.53), METAL)
    for j in range(4):
        m.box("Slot", (0, -0.263, 3.53 + 0.046 * j), (0.19, 0.012, 0.015), INK)
    loop = m.ring("Service loop", (0, 0, 0), 0.31, 0.042, INK)
    loop.location = (0.16, 0, 4)
    loop.rotation_euler.y = pi / 2
    m.curve("Conduit", [(0.1, 0, 0), (0.17, 0, 3), (0.13, -0.16, 3.4)], 0.026, INK)


def wire(m):
    # The span is 10 m along local +X between two utility poles.
    for z in (4.7, 5.9):
        for y in (-0.48, 0, 0.48):
            m.curve(
                "Wire",
                [(0, y, z), (5, y, z - 0.57 - y * 0.25), (10, y, z)],
                0.016 if z > 5 else 0.024,
                INK,
            )


def lamp(m):
    m.lathe(
        "Column",
        (0, 0, 0),
        [
            (0, 0.195),
            (0.08, 0.195),
            (0.12, 0.13),
            (0.52, 0.125),
            (0.64, 0.081),
            (4.45, 0.056),
        ],
        TEAL,
    )
    for z in (0.12, 0.55, 3.94):
        m.cyl("Band", (0, 0, z), 0.136 if z < 1 else 0.079, 0.05, BRASS)
    m.curve(
        "Neck",
        [(0, 0, 4.26), (0, -0.14, 4.71), (0, -0.68, 4.96), (0, -1.14, 4.96)],
        0.061,
        TEAL,
    )
    m.ball("Fixture", (0, -1.29, 4.95), (0.22, 0.46, 0.105), TEAL)
    m.ball("Light", (0, -1.31, 4.9), (0.192, 0.42, 0.083), MILK)


def sign(m, name):
    h = 2.56
    m.cyl("Post", (0, 0, h / 2), 0.05, h, METAL)
    for i in range(5):
        m.cyl("Band", (0, 0, 0.24 + i * 0.165), 0.054, 0.165, RED if i % 2 else MILK)
    m.box("Enamel", (0, -0.061, h), (1.42, 0.085, 0.48), "245993", 0.04)
    m.box("Border", (0, -0.106, h), (1.36, 0.008, 0.423), MILK)
    m.box("Blue", (0, -0.112, h), (1.33, 0.008, 0.395), "245993")
    text(m, name, (0, -0.121, h), 0.237, "FFFFFF")


def bin_cart(m):
    m.lathe(
        "Bin", (0, 0, 0), [(0.08, 0.21), (0.81, 0.277), (0.86, 0.275)], "339475", 12
    )
    m.cyl("Lid", (0, 0, 0.88), 0.299, 0.085, "14685C", 0.02)
    m.box("Handle", (0, 0.04, 0.95), (0.21, 0.065, 0.066), TEAL)
    for s in (-1, 1):
        m.rod("Wheel", (0.195 * s, 0, 0.103), (0.25 * s, 0, 0.103), 0.103, INK)


def hydrant(m):
    m.lathe(
        "Trụ",
        (0, 0, 0),
        [
            (0, 0.18),
            (0.08, 0.18),
            (0.12, 0.12),
            (0.65, 0.13),
            (0.72, 0.165),
            (0.77, 0.16),
            (0.85, 0.075),
        ],
        RED,
    )
    m.rod("Valve", (-0.23, 0, 0.51), (0.23, 0, 0.51), 0.087, RED)
    for s in (-1, 1):
        m.rod("Cap", (0.216 * s, 0, 0.51), (0.26 * s, 0, 0.51), 0.095, BRASS)
    m.cyl("Nut", (0, 0, 0.86), 0.07, 0.065, BRASS, n=6)
    m.cyl("Collar", (0, 0, 0.68), 0.17, 0.055, MILK)


def box_meter(m):
    m.box("Base", (0, 0, 0.13), (0.88, 0.49, 0.26), KERB)
    m.box("Cabinet", (0, 0, 0.84), (0.81, 0.42, 1.2), "79978D", 0.035)
    m.box("Door", (0, -0.22, 0.84), (0.735, 0.027, 1.08), "A2BBA7")
    for i in range(5):
        m.box("Vent", (0, -0.237, 1.05 + 0.05 * i), (0.42, 0.009, 0.018), TEAL)
    m.box("Latch", (0.27, -0.247, 0.8), (0.041, 0.035, 0.16), INK)


def planter(m):
    m.box("Bed", (0, 0, 0.14), (1.22, 0.84, 0.28), "B55939", 0.055)
    m.box("Rim", (0, 0, 0.3), (1.32, 0.94, 0.115), "EA9466", 0.04)
    m.box("Soil", (0, 0, 0.355), (1.17, 0.79, 0.045), "724335")
    # Low ornamental planting leaves the centre free for the phase 18 tree socket.
    for i in range(10):
        a = i * pi / 5
        m.ball(
            "Ground cover",
            (0.39 * cos(a), 0.235 * sin(a), 0.417),
            (0.21, 0.15, 0.13 + 0.05 * (i % 3)),
            ("39775B", "619B48", "A8C750")[i % 3],
            12,
        )


def bollard(m):
    m.cyl("Foot", (0, 0, 0.048), 0.125, 0.096, INK)
    m.cyl("Bollard", (0, 0, 0.39), 0.074, 0.7, RED)
    for z in (0.48, 0.64):
        m.cyl("Reflector", (0, 0, z), 0.076, 0.077, MILK)


def crossing(m):
    m.cyl("Post", (0, 0, 1.28), 0.044, 2.56, METAL)
    m.box("Blue", (0, -0.07, 2.52), (0.72, 0.08, 0.72), "1C63A5")
    m.mesh(
        "Triangle",
        [(-0.31, 0, -0.25), (0.31, 0, -0.25), (0, 0, 0.282)],
        [(0, 1, 2)],
        (0, -0.113, 2.52),
        "FFFFFF",
        False,
    )
    m.ball("Head", (0, -0.122, 2.612), (0.039, 0.01, 0.039), INK)
    for x, z, u, v in [
        (0, 0.05, -0.036, -0.065),
        (-0.032, -0.04, 0.066, -0.182),
        (-0.026, -0.05, -0.12, -0.166),
        (-0.081, -0.06, 0, 0.031),
        (0.006, 0.031, 0.089, -0.04),
    ]:
        m.rod("Walk", (x, -0.125, 2.52 + z), (u, -0.125, 2.52 + v), 0.02, INK)


def fence(m):
    for x in (-0.69, 0.69):
        m.cyl("Post", (x, 0, 0.48), 0.044, 0.96, TEAL)
        m.ball("Cap", (x, 0, 0.96), (0.065,) * 3, BRASS)
    for i in range(9):
        m.box("Picket", (-0.56 + i * 0.14, 0, 0.54), (0.03, 0.032, 0.63), TEAL)
    for z in (0.22, 0.85):
        m.rod("Rail", (-0.69, 0, z), (0.69, 0, z), 0.038, TEAL)


def bench(m):
    for x in (-0.63, 0.63):
        m.box("Leg", (x, 0, 0.22), (0.12, 0.5, 0.44), KERB)
        m.rod("Support", (x, 0.17, 0.34), (x, 0.29, 0.916), 0.05, TEAL)
    for i in range(4):
        m.box("Seat", (0, -0.18 + 0.12 * i, 0.448), (1.65, 0.11, 0.061), "BB6739")
    for i in range(3):
        m.box(
            "Back",
            (0, 0.196 + 0.026 * i, 0.63 + i * 0.11),
            (1.65, 0.053, 0.1),
            "C97A43",
        )


def bike(m):
    for i in range(4):
        x = i * 0.38 - 0.57
        m.curve(
            "Rack",
            [
                (x, -0.28, 0),
                (x, -0.25, 0.49),
                (x, 0, 0.61),
                (x, 0.25, 0.49),
                (x, 0.28, 0),
            ],
            0.028,
            METAL,
        )


def plate(m):
    m.box("Biển số", (0, -0.015, 0), (0.36, 0.03, 0.22), "1D5998")
    text(m, "18", (0, -0.034, 0), 0.198, MILK)


def asphalt(m, w, h):
    m.box("Asphalt", (w / 2, h / 2, -0.055), (w, h, 0.11), ROAD, 0)


def tactile(m, dots):
    m.box("Pad", (0.5, 0.5, 0.07), (1, 1, 0.16), KERB, 0.006)
    m.box("Strip", (0.5, 0.5, 0.15), (0.994, 0.395, 0.012), "E4A634", 0.005)
    for i in range(4):
        y = 0.383 + 0.078 * i
        if dots:
            for j in range(12):
                m.cyl("Stud", (0.06 + j * 0.08, y, 0.158), 0.021, 0.011, "F6C03F", n=12)
        else:
            m.box("Bar", (0.5, y, 0.158), (0.952, 0.036, 0.01), "F6C03F", 0.004)


def cone(m):
    m.box("Base", (0, 0, 0.035), (0.425, 0.425, 0.07), INK, 0.021)
    m.lathe(
        "Cone", (0, 0, 0), [(0.055, 0.188), (0.62, 0.048), (0.638, 0.036)], "FF6028"
    )
    for h in (0.236, 0.437):
        r = 0.188 - (h - 0.055) * 0.248 + 0.003
        m.lathe("Tape", (0, 0, h), [(0, r), (0.084, r - 0.0208)], "FFFFFF")


def stop_sign(m):
    m.cyl("Post", (0, 0, 1.37), 0.054, 2.74, TEAL)
    m.box("Bus stop", (0, -0.065, 2.56), (0.8, 0.075, 0.84), "2464A6", 0.037)
    m.box("White", (0, -0.109, 2.657), (0.688, 0.03, 0.527), "FFFFFF", 0.014)
    m.box("Bus", (0, -0.131, 2.693), (0.483, 0.03, 0.262), INK)
    for x in (-0.139, 0, 0.139):
        m.box("Window", (x, -0.152, 2.738), (0.12, 0.02, 0.105), "E6F9F7")
    for x in (-0.129, 0.129):
        m.rod("Tyre", (x, -0.16, 2.55), (x, -0.17, 2.55), 0.055, INK)
    text(m, "XE BUÝT", (0, -0.117, 2.257), 0.143, "FFFFFF")


PARTS = {
    "road": ("Làn đường 5 × 3 m", "base", lambda m: asphalt(m, 5, 3)),
    "alley": ("Lòng hẻm 5 × 7 m", "base", lambda m: asphalt(m, 5, 7)),
    "concrete": (
        "Đường bê tông",
        "base",
        lambda m: m.box("Concrete", (1, 1, -0.055), (2, 2, 0.11), "9C9B96", 0.007),
    ),
    "paver": ("Vỉa hè đất nung", "base", lambda m: paving(m, True)),
    "sand": ("Vỉa hè màu cát", "base", lambda m: paving(m, False)),
    "corner_l": ("Bó vỉa cong trái", "base", lambda m: corner(m, False)),
    "corner_r": ("Bó vỉa cong phải", "base", lambda m: corner(m, True)),
    "kerb": (
        "Bó vỉa thẳng",
        "base",
        lambda m: m.box("Kerb", (0.5, 0.081, 0.075), (0.996, 0.162, 0.15), KERB, 0.018),
    ),
    "ramp": ("Dốc lên hè", "base", ramp),
    "step": (
        "Bậc thềm",
        "walk",
        lambda m: m.box("Step", (0, 0, 0.073), (1.65, 0.405, 0.146), KERB, 0.025),
    ),
    "drain": ("Song thoát nước", "road", drain),
    "cover": ("Nắp cống", "road", manhole),
    "crossing": ("Vạch qua đường", "road", zebra),
    "divider": (
        "Vạch phân làn",
        "road",
        lambda m: m.box("Dash", (0, 0, 0.003), (1.36, 0.12, 0.006), "F8BE4E", 0.002),
    ),
    "stop": (
        "Vạch dừng",
        "road",
        lambda m: m.box("Stop", (0, 0, 0.003), (0.22, 2.64, 0.006), "FFFADE", 0.002),
    ),
    "edge": (
        "Vạch mép đường",
        "road",
        lambda m: m.box("Edge", (0, 0, 0.003), (1, 0.082, 0.006), "EDE3C8", 0),
    ),
    "pole": ("Cột điện", "walk", pole),
    "span": ("Nhịp dây 10 m", "walk", wire),
    "lamp": ("Đèn đường", "walk", lamp),
    "alley_sign": ("Biển hẻm", "walk", lambda m: sign(m, "HẺM 18")),
    "street_sign": ("Biển tên đường", "walk", lambda m: sign(m, "ĐƯỜNG ME")),
    "number": ("Biển số nhà", "wall", plate),
    "pedestrian": ("Biển qua đường", "walk", crossing),
    "bin": ("Thùng rác", "walk", bin_cart),
    "hydrant": ("Trụ cứu hỏa", "walk", hydrant),
    "box": ("Tủ điện", "walk", box_meter),
    "bed": ("Bồn cây", "walk", planter),
    "post": ("Trụ phản quang", "walk", bollard),
    "fence": ("Hàng rào", "walk", fence),
    "bench": ("Ghế chờ", "walk", bench),
    "bike": ("Giá để xe", "walk", bike),
    "tactile": ("Gạch dẫn hướng", "base", lambda m: tactile(m, False)),
    "dots": ("Gạch cảnh báo", "base", lambda m: tactile(m, True)),
    "cone": ("Cọc tiêu", "road", cone),
    "bus": ("Biển xe buýt", "walk", stop_sign),
}
