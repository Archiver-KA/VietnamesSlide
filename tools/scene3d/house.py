"""Phase 20 · Modular Vietnamese townhouses, shop interiors and seven venues."""

import bpy
import house_rooms
from contract import require
from ensemble import setup
from house_parts import maker
from kit import cli, publish, sources
from mathutils import Vector
from PIL import Image
from room_library import view, write_json
from room_scenes import save
from shapes import Model
from studio import link

FACADE = "architecture/townhouse.json"
FILES = (FACADE, "architecture/interiors.json")
MAKE = {**{key: maker(key) for key in sources(FACADE)}, **house_rooms.MAKE}


def outdoor(scene):
    """Warm afternoon sun from the upper left and a cool sky fill."""
    for light in [o for o in scene.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(light, do_unlink=True)
    for name, ray, power, color, size in (
        ("Sun", (0.62, 1.0, -0.92), 3.3, (1, 0.87, 0.69), 0.07),
        ("Sky", (-0.5, 0.75, -0.7), 1.0, (0.74, 0.87, 1), 1.2),
        ("Bounce", (0.1, 1, 0.12), 0.55, (1, 0.88, 0.74), 1.4),
    ):
        data = bpy.data.lights.new(name, "SUN")
        data.energy, data.color, data.angle = power, color, size
        o = link(scene.collection, name, data, (0, 0, 0))
        o.rotation_euler = Vector(ray).to_track_quat("-Z", "Y").to_euler()
    scene.world.color = (0.5, 0.57, 0.62)
    scene.render.film_transparent = False
    scene.view_settings.exposure = -0.42


def aim(scene, target, span, size, pitch, yaw):
    view(scene, span, *size, pitch=pitch, yaw=yaw)
    cam = scene.camera
    cam.location = Vector(target) + cam.rotation_euler.to_matrix() @ Vector((0, 0, 42))


def interior_light(scene, x, y=1.3, z=2.75):
    data = bpy.data.lights.new("Room", "AREA")
    data.energy, data.color, data.size = 62, (1, 0.89, 0.72), 1.5
    link(scene.collection, "Room", data, (x, y, z))


def row(folder):
    """Raise all seven recipes side by side, then photograph each interior."""
    from world_kit import World, venues

    scene = setup()
    scene.name = "Easy Viet • Nhà phố"
    outdoor(scene)
    plan = venues()
    world = World(scene)
    ground = Model(scene.collection)
    total = sum(v["width"] for v in plan.values())
    ground.box("Pavement", (0, -1.1, -0.1), (total + 1.2, 2.4, 0.2), "DCCBA8", 0.04)
    ground.box("Kerb", (0, -2.36, -0.13), (total + 1.2, 0.16, 0.2), "F5EAD0", 0.03)
    ground.box("Street", (0, 0, -0.3), (150, 150, 0.1), "A8C6C0", 0)
    x = -total / 2
    layers, centres = {}, {}
    for key, spec in plan.items():
        centres[key] = x + spec["width"] / 2
        layers[key] = world.erect(key, spec, (centres[key], 0, 0))
        interior_light(scene, centres[key])
        x += spec["width"]
    scene.render.image_settings.color_mode = "RGB"
    scene.cycles.samples = 12
    scene.cycles.max_bounces = 3
    aim(scene, (0, 0, 4.1), total + 3.4, (2400, 1150), 13, 14)
    write_json(folder / "venues.json", world.records)
    bpy.ops.file.make_paths_relative()
    save(folder, "venues", scene)
    scene.render.filepath = str(folder / "venues.png")
    bpy.ops.render.render(write_still=True)
    # The same file without upper floors and frontage shows the rooms.
    size = (620, 560)
    sheet = Image.new("RGB", (size[0] * 4, size[1] * 2), "#A8C6C0")
    for groups in layers.values():
        for layer in groups.values():
            layer.hide_render = True
    for i, key in enumerate(plan):
        groups = layers[key]
        groups["shell"].hide_render = groups["inside"].hide_render = False
        hidden = [o for o in groups["shell"].objects if o.location.z > 1]
        for o in hidden:
            o.hide_render = True
        aim(scene, (centres[key], 1.2, 1.55), 4.9, size, 11, 0)
        scene.render.filepath = str(folder / "room.png")
        bpy.ops.render.render(write_still=True)
        with Image.open(scene.render.filepath) as tile:
            require(tile.size == size, "room tile")
            sheet.paste(tile, (i % 4 * size[0], i // 4 * size[1]))
        for g in (groups["shell"], groups["inside"]):
            g.hide_render = True
    (folder / "room.png").unlink()
    sheet.save(folder / "rooms.png", optimize=True)


if __name__ == "__main__":
    folder, args = cli(__doc__)
    publish(folder, "house", "Nhà phố", sources(*FILES), MAKE, sheet=not args.draft)
    row(folder)
