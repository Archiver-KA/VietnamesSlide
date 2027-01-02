"""A Blender Asset Browser sheet with one camera-facing preview per collection."""

import bpy
from contract import require
from mathutils import Vector
from PIL import Image
from room_library import view
from room_scenes import save
from shapes import Model
from studio import link, rgb


def daylight(scene, rotation):
    """Even, directional light. Area lamps would sit between the tiles."""
    for light in [o for o in scene.objects if o.type == "LIGHT"]:
        bpy.data.objects.remove(light, do_unlink=True)
    for name, ray, power, color in [
        ("key", (0.55, -0.62, -0.72), 3.1, "#FFE9CF"),
        ("fill", (-0.8, -0.12, -0.6), 0.95, "#DDEEFF"),
        ("rim", (-0.25, -0.5, 0.75), 0.9, "#FFF2D7"),
    ]:
        data = bpy.data.lights.new(name, "SUN")
        data.energy, data.color, data.angle = power, rgb(color), 0.35
        obj = link(scene.collection, name, data, (0, 0, 0))
        obj.rotation_euler = (
            (rotation @ Vector(ray)).to_track_quat("-Z", "Y").to_euler()
        )


def catalogue(
    folder,
    scene,
    groups,
    inventory,
    *,
    columns=7,
    title="Hạ tầng",
    library="street-library",
    pitch=28,
    tile=232,
):
    rows = (len(groups) + columns - 1) // columns
    scene.name = "Easy Viet • " + title
    view(scene, columns, columns * tile, rows * tile, pitch=pitch, yaw=25)
    rotation = scene.camera.rotation_euler.to_matrix()
    daylight(scene, rotation)
    for i, (key, g) in enumerate(groups.items()):
        scene.collection.children.unlink(g)
        low, high = map(Vector, inventory[key]["bounds"])
        width = high - low
        extent = max(
            sum(abs(col[j]) * width[j] for j in range(3))
            for col in list(rotation.col)[:2]
        )
        scale = 0.81 / extent
        pos = rotation @ Vector(
            (i % columns - (columns - 1) / 2, (rows - 1) / 2 - i // columns, 0)
        ) - (low + high) * (0.5 * scale)
        Model(scene.collection).instance(g, "Preview." + key, pos, scale)
    scene.world.color = (0.57, 0.64, 0.71)
    scene.render.filepath = str(folder / "catalog.png")
    scene.cycles.samples = 5
    bpy.ops.render.render(write_still=True)
    with Image.open(scene.render.filepath) as sheet:
        for i, (key, g) in enumerate(groups.items()):
            x, y = i % columns * tile, i // columns * tile
            item = sheet.crop((x, y, x + tile, y + tile))
            box = item.getchannel("A").getbbox()
            require(box and min(box[0], box[1], tile - box[2], tile - box[3]) > 2, key)
            with bpy.context.temp_override(id=g):
                path = folder / "preview.png"
                item.save(path)
                bpy.ops.ed.lib_id_load_custom_preview(filepath=str(path))
                path.unlink()
    save(folder, library, scene)
