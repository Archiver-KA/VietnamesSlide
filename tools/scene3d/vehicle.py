"""Phase 21 · Vietnamese motorbikes, bicycles and road vehicles."""

from math import radians

import bpy
from contract import read
from ensemble import setup
from kit import cli, publish, sources
from mathutils import Matrix, Vector
from posed import place, rider
from room_library import view, write_json
from shapes import Model
from street_catalog import daylight
from vehicle_parts import MAKE

FILES = ("vehicles/motor.json",)
RIDERS = (("scooter", "minh"), ("cub", "vy"), ("ebike", "nhi"), ("bicycle", "khoi"))


def riders(folder):
    """Prove that one riding pose reads the shared anchors of four vehicles."""
    records = read(folder / "inventory.json")
    scene = setup()
    with bpy.data.libraries.load(str(folder / "vehicle-library.blend"), link=True) as (
        _,
        dst,
    ):
        dst.collections = [records[v]["collection"] for v, _ in RIDERS]
    yaw = radians(-52)
    report = {}
    for i, (vehicle, actor) in enumerate(RIDERS):
        base = Vector((1.55 * (i - 1.5), 0, 0))
        group = bpy.data.collections[records[vehicle]["collection"]]
        Model(scene.collection).instance(group, vehicle, base, yaw=yaw)
        person, at = rider(scene, actor, records[vehicle], look=0.1)
        place(scene, person, base + Matrix.Rotation(yaw, 3, "Z") @ at, yaw)
        report[vehicle] = {
            "actor": actor,
            "saddle": [round(v, 4) for v in at],
            "feetAboveRest": round(person.lift, 4),
        }
    view(scene, 6.5, 1600, 820, 0.84, 14, 0)
    daylight(scene, scene.camera.rotation_euler.to_matrix())
    scene.render.film_transparent = False
    scene.world.color = (0.66, 0.74, 0.72)
    scene.view_settings.exposure = -0.3
    scene.cycles.samples = 10
    scene.render.filepath = str(folder / "riders.png")
    bpy.ops.render.render(write_still=True)
    write_json(folder / "riders.json", report)


if __name__ == "__main__":
    folder, args = cli(__doc__)
    publish(
        folder,
        "vehicle",
        "Phương tiện",
        sources(*FILES),
        MAKE,
        columns=5,
        tile=400,
        pitch=20,
        sheet=not args.draft,
    )
    riders(folder)
