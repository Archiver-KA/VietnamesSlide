"""Plant the existing street sockets and keep both libraries relocatable."""

import argparse
import shutil
from math import radians
from pathlib import Path

import bpy
from contract import SOURCE, digest, number, read, require
from room_library import write_json
from room_scenes import save
from shapes import Model
from street import render

STREET = SOURCE.parent / "reference/street-v1"
PLAN = SOURCE / "world-v1/saigon-plants.json"


def validate(planting, inventory, sockets):
    require(set(planting) == set(sockets), "assign each tree socket once")
    for mark, (uid, yaw) in planting.items():
        require(uid in inventory and number(yaw), mark)
        require(inventory[uid]["mount"] == "soil", "soil anchor")


def plant(folder, plan, draft):
    inventory = read(folder / "inventory.json")
    spec = read(STREET / "placements.json")["source"]
    street = STREET / "street-library.blend"
    dest = folder / street.name
    if dest.exists():
        require(digest(street) == digest(dest), "different street library")
    else:
        shutil.copyfile(street, dest)
    bpy.ops.wm.open_mainfile(filepath=str(STREET / "saigon.blend"), use_scripts=False)
    scene = bpy.context.scene
    scene.name = "Easy Viet • Phố xanh"
    sockets = {
        o.name: o
        for o in bpy.data.collections["Sockets"].objects
        if o.name.startswith("Tree.")
    }
    validate(plan, inventory, sockets)
    for lib in bpy.data.libraries:
        require(lib.filepath == "//street-library.blend", "unexpected dependency")
        lib.filepath = str(dest)
    with bpy.data.libraries.load(str(folder / "flora-library.blend"), link=True) as (
        _,
        out,
    ):
        out.collections = [
            inventory[k]["collection"] for k in sorted({x[0] for x in plan.values()})
        ]
    groups = {g["key"]: g for g in out.collections}
    g = bpy.data.collections.new("Flora")
    scene.collection.children.link(g)
    records = {}
    for mark, (uid, yaw) in plan.items():
        obj = Model(g).instance(
            groups[uid], "Plant." + mark, sockets[mark].location, yaw=radians(yaw)
        )
        obj["socket"] = mark
        obj.empty_display_size = 0.16
        records[mark] = {"asset": uid, "at": list(obj.location), "yaw": yaw}
    bpy.context.view_layer.update()
    # Keep the phase-17 orthographic projection. Start the cafe shot in the
    # roadway so the opposite pavement stays behind the near plane.
    camera = scene.objects["cafe"]
    camera.data.clip_start = 37.6
    write_json(folder / "plants.json", records)
    bpy.ops.file.make_paths_relative()
    save(folder, "saigon-green", scene)
    render(folder, scene, spec, draft)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--plan", type=Path, default=PLAN)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    plant(args.folder.resolve(), read(args.plan), args.draft)
