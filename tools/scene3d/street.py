"""Build a modular street library and a linked, editable 20 m Saigon corner."""

import argparse
from math import radians
from pathlib import Path

import bpy
from contract import SOURCE, number, read, require
from ensemble import add, setup
from mathutils import Vector
from people import catalog
from room_library import bounds, view, write_json
from room_scenes import save
from shapes import Model
from street_catalog import catalogue
from street_flats import flat
from street_parts import PARTS, RISE
from studio import link

PLAN = SOURCE / "world-v1/saigon.json"


def library(folder, draft):
    scene = setup()
    groups = {}
    inventory = {}
    for key, (name, mount, make) in PARTS.items():
        g = bpy.data.collections.new("EV.Street." + key)
        scene.collection.children.link(g)
        make(Model(g))
        g.asset_mark()
        g.asset_data.description = name
        for tag in ("Easy Viet", "Sài Gòn", mount):
            g.asset_data.tags.new(tag)
        g["key"] = key
        groups[key] = g
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    for key, g in groups.items():
        points = []
        for o in g.objects:
            ev = o.evaluated_get(deps)
            mesh = ev.to_mesh()
            points.extend(ev.matrix_world @ v.co for v in mesh.vertices)
            ev.to_mesh_clear()
        name, mount, _ = PARTS[key]
        inventory[key] = {
            "name": name,
            "collection": g.name,
            "mount": mount,
            "bounds": bounds(points),
        }
    write_json(folder / "inventory.json", inventory)
    if draft:
        bpy.data.libraries.write(
            str(folder / "street-library.blend"),
            set(groups.values()),
            compress=True,
            fake_user=True,
        )
    else:
        catalogue(folder, scene, groups, inventory)
    return inventory


def check(plan):
    require(set(plan["cameras"]) == {"saigon", "cafe"}, "camera names")
    for c in plan["cameras"].values():
        require(
            len(c["size"]) == 2
            and all(type(v) == int and 64 <= v <= 4096 for v in c["size"]),
            "resolution",
        )
        require(
            len(c["target"]) == 3
            and all(number(v) for v in [*c["target"], c["yaw"], c["pitch"], c["span"]])
            and c["span"] > 0,
            "camera",
        )
    people = catalog()
    edge = -10
    ids = set()
    for f in plan["frontages"]:
        require(
            f["id"] not in ids and f["width"] >= 3 and f["style"] in range(3), "lot"
        )
        require(abs(f["x"] - f["width"] / 2 - edge) < 1e-5, "frontage seam")
        edge += f["width"]
        ids.add(f["id"])
    require(abs(edge - 1) < 1e-5, "keep the alley clear")
    placed = {}
    for a in plan["cast"]:
        key = a["id"]
        x, y = a["at"]
        require(key in people and key not in placed and number(a["yaw"]), "cast")
        require(-9.7 < x < 0.7 and 0.35 < y < 2.55, "actor off main sidewalk")
        require(
            all((x - u) ** 2 + (y - v) ** 2 > 0.75**2 for u, v in placed.values()),
            "actor overlap",
        )
        placed[key] = (x, y)
    poles = {(r[1], r[2]) for r in plan["walk"] if r[0] == "pole"}
    for key, x, y, *angle in plan["walk"]:
        require(all(number(v) for v in [x, y, *angle]), "walk coordinates")
        if key == "span":
            require(
                not any(angle)
                and (x, y) in poles
                and any(
                    abs(x + 10 - u) < 0.001 and abs(y - v) < 0.001 for u, v in poles
                ),
                "wire endpoints",
            )
        else:
            require(
                all((x - u) ** 2 + (y - v) ** 2 > 0.45**2 for u, v in placed.values()),
                "fixture at actor",
            )
        require(
            key in PARTS and PARTS[key][1] == "walk" and len(angle) <= 1, "walk part"
        )
        require(
            (-10 < x < 10 and -8 < y < -6)
            or (-10 < x < 2 and 0 < y < 3 and not (1 <= x < 2 and y < 1))
            or (1 < x < 3 and 1 <= y < 7)
            or (8 < x < 10 and 1 < y < 7)
            or (9 < x < 10 and 0 < y <= 1),
            "walk support",
        )


def layout(put):
    for x in range(-10, 10, 5):
        for y in (-6, -3):
            put("road", x, y)
    put("alley", 3, 0)
    for x in range(-10, 10):
        for y in range(-8, 7):
            if -6 <= y < 0 or (y >= 0 and 3 <= x < 8) or (y >= 3 and x < 1):
                continue
            if y == 0 and x in (2, 8):
                put("corner_l" if x == 2 else "corner_r", x, y)
            elif y == -8:
                put("dots" if x in (1, 6) else "tactile", x, y)
            elif x == 1 and y in (-7, 0):
                put(
                    "ramp",
                    x if y == 0 else x + 1,
                    0 if y == 0 else -6,
                    180 if y < 0 else 0,
                )
            else:
                put("sand" if y in (0, -7) or x in (2, 8) else "paver", x, y)
        if x != 1:
            put("kerb", x + 1, -5.838, 180)
            if x < 2 or x >= 9:
                put("kerb", x, -0.162)
        if x < 0 or x >= 8:
            put("edge", x + 0.5, -0.73)
            put("edge", x + 0.5, -5.46)
    for y in range(1, 7):
        put("kerb", 3.162, y, 90)
        put("kerb", 7.838, y + 1, -90)
    for x in (-8.77, -5.88, -2.99, 9.03):
        put("divider", x, -3)
    put("crossing", 1.5, -3)
    put("stop", -0.15, -4.55)
    put("stop", 4.34, 1, 90)
    put("cover", -4.48, -1.7)
    put("cover", 6.4, 4.39)
    for y in (4.95, 5.82):
        put("cone", 7.46, y)
    for x in (-8.5, -2.15, 9.42):
        put("drain", x, -0.385)
    for x in (-7.42, 5.48):
        put("drain", x, -5.62)


def foundation(surface):
    """The solid diorama base under paving, lots and the alley corners."""
    surface.box("Studio", (0, 0, -0.51), (110, 110, 0.12), "CADBD7", 0)
    surface.box("Base", (0, -0.5, -0.263), (20, 15, 0.374), "CE9364", 0.094)
    surface.box("Edge", (0, -0.5, -0.073), (20, 15, 0.12), "F5CF8F", 0.042)
    surface.box("Lot slab", (-4.5, 5, 0.052), (11, 4, 0.196), "C6BAA2", 0.008)
    for x in (2.5, 8.5):
        surface.box("Corner asphalt", (x, 0.5, -0.04), (1, 1, 0.08), "495665", 0)


def build(folder, plan, inventory):
    scene = setup()
    scene.name = "Easy Viet • Sài Gòn"
    scene.unit_settings.system = "METRIC"
    scene.frame_set(1)
    scene.render.film_transparent = False
    scene.world.color = (0.42, 0.54, 0.73)
    scene.cycles.samples = 8
    scene.view_settings.exposure = -0.32
    for label, xyz, power, size in [
        ("key", (-8, -9, 16), 2700, 8),
        ("fill", (10, -6, 12), 1350, 9),
        ("rim", (3, 9, 15), 2600, 7),
    ]:
        ob = scene.objects[label]
        ob.location = xyz
        ob.rotation_euler = (-Vector(xyz)).to_track_quat("-Z", "Y").to_euler()
        ob.data.energy = power
        ob.data.size = size
    sun = bpy.data.lights.new("Sun", "SUN")
    sun.energy = 3.55
    sun.color = (1, 0.851, 0.652)
    sun.angle = 0.095
    link(scene.collection, "Sun", sun, (-6, -10, 14)).rotation_euler = (
        Vector((11, 6, -14)).to_track_quat("-Z", "Y").to_euler()
    )

    def group(name):
        g = bpy.data.collections.new(name)
        scene.collection.children.link(g)
        return g

    with bpy.data.libraries.load(str(folder / "street-library.blend"), link=True) as (
        _,
        dst,
    ):
        dst.collections = [v["collection"] for v in inventory.values()]
    parts = {g["key"]: g for g in dst.collections}
    surface = Model(group("Street"))
    walk = Model(group("Fixtures"))
    markers = group("Sockets")
    blocks = group("Temporary facades")
    figures = group("Scale • Vy & Minh")
    foundation(surface)
    records = []

    def put(key, x, y, yaw=0, z=None):
        mount = inventory[key]["mount"]
        if z is None:
            z = RISE if mount == "walk" else 0
        dest = walk if mount == "walk" else surface
        o = dest.instance(parts[key], key, (x, y, z), yaw=radians(yaw))
        o.empty_display_size = 0.15
        records.append({"asset": key, "at": [x, y, z], "yaw": yaw})

    layout(put)
    for row in plan["walk"]:
        put(*row)

    def socket(name, pos):
        obj = link(markers, name, None, pos)
        obj.empty_display_type = "ARROWS"
        obj.empty_display_size = 0.42
        return obj

    for spec in plan["frontages"]:
        x, w = spec["x"], spec["width"]
        label = spec["id"]
        obj = socket("Front." + label, (x, 3, RISE))
        obj["widthM"] = w
        obj["depthM"] = 4
        g = bpy.data.collections.new("Flat." + label)
        flat(Model(g), spec["style"], w)
        if label == "cafe":
            Model(g).instance(parts["number"], "Number", (-w / 2 + 0.165, -0.19, 1.68))
        Model(g).instance(parts["step"], "Step", (0, -0.404, 0))
        Model(blocks).instance(g, "Screen." + label, (x, 3, RISE))
    for i, (key, x, y, *_) in enumerate(plan["walk"]):
        if key == "bed":
            socket(f"Tree.{i}", (x, y, RISE + 0.377))
    people = catalog()
    for actor in plan["cast"]:
        key = actor["id"]
        obj = add(scene, people[key])
        figures.objects.link(obj)
        scene.collection.objects.unlink(obj)
        obj.location = (*actor["at"], RISE)
        obj.rotation_euler.z = radians(actor["yaw"])
        obj["heightCm"] = people[key].person["heightCm"]
    scene.frame_set(1)
    write_json(folder / "placements.json", {"source": plan, "parts": records})
    for i, (name, c) in enumerate(plan["cameras"].items()):
        if i:
            scene.camera = link(
                scene.collection, name, scene.camera.data.copy(), (0, 0, 0)
            )
        view(scene, c["span"], *c["size"], pitch=c["pitch"], yaw=c["yaw"])
        scene.camera.name = name
        scene.camera.location = Vector(
            c["target"]
        ) + scene.camera.rotation_euler.to_matrix() @ Vector((0, 0, 42))
    scene.camera = scene.objects["saigon"]
    scene.render.resolution_x, scene.render.resolution_y = plan["cameras"]["saigon"][
        "size"
    ]
    save(folder, "saigon", scene)
    return scene


def render(folder, scene, plan, draft):
    for name, c in plan["cameras"].items():
        scene.camera = scene.objects[name]
        scene.render.resolution_x, scene.render.resolution_y = c["size"]
        scene.render.resolution_percentage = 52 if draft else 100
        scene.cycles.samples = 3 if draft else 9
        scene.render.filepath = str(folder / (name + ".png"))
        bpy.ops.render.render(write_still=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--config", type=Path, default=PLAN)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    plan = read(args.config)
    check(plan)
    folder = args.folder.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    scene = build(folder, plan, library(folder, args.draft))
    render(folder, scene, plan, args.draft)
