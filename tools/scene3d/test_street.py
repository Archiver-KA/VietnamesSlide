"""Check metric supports, placement records and a relocated Blender set."""

import shutil
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

import bpy
from contract import read
from PIL import Image
from street import PARTS, PLAN, RISE, check, layout

OUT = Path(__file__).resolve().parents[2] / "assets/reference/street-v1"


class StreetTest(unittest.TestCase):
    def setUp(self):
        self.plan = read(PLAN)
        self.inventory = read(OUT / "inventory.json")

    def test_reject_invalid_edits(self):
        check(self.plan)
        for mutate in (
            lambda p: p["cast"][1].update(at=p["cast"][0]["at"]),
            lambda p: p["cast"][1].update(at=[-1, -3]),
            lambda p: p["walk"].append(["box", *p["cast"][0]["at"]]),
            lambda p: p["frontages"][1].update(width=3.5),
            lambda p: p["walk"].pop(0),
            lambda p: p["walk"].append(["road", 0, 0.5]),
            lambda p: p["walk"].append(["bin", 1.5, 0.6]),
            lambda p: p["cameras"].update(unknown={}),
        ):
            trial = deepcopy(self.plan)
            mutate(trial)
            with self.assertRaises(ValueError):
                check(trial)

    def test_inventory(self):
        bpy.ops.wm.open_mainfile(
            filepath=str(OUT / "street-library.blend"), use_scripts=False
        )
        self.assertEqual(list(PARTS), list(self.inventory))
        self.assertEqual(len(PARTS), 35)
        for key, part in self.inventory.items():
            g = bpy.data.collections[part["collection"]]
            self.assertEqual(g["key"], key)
            self.assertIsNotNone(g.asset_data)
            self.assertTrue(g.preview.image_size[0])
            self.assertEqual(part["mount"], PARTS[key][1])
            self.assertTrue(all(a < b for a, b in zip(*part["bounds"], strict=True)))
        self.assertAlmostEqual(self.inventory["paver"]["bounds"][1][2], RISE)
        self.assertAlmostEqual(self.inventory["sand"]["bounds"][1][2], RISE)
        self.assertEqual(self.inventory["road"]["bounds"][1], [5, 3, 0])
        self.assertLess(self.inventory["pole"]["bounds"][1][0], 0.5)

    def test_layout(self):
        doc = read(OUT / "placements.json")
        self.assertEqual(doc["source"], self.plan)
        rows = []

        def place(key, x, y, yaw=0):
            z = RISE if PARTS[key][1] == "walk" else 0
            rows.append({"asset": key, "at": [x, y, z], "yaw": yaw})

        layout(place)
        for row in self.plan["walk"]:
            place(*row)
        self.assertEqual(rows, doc["parts"])
        road = [r["at"] for r in rows if r["asset"] == "road"]
        self.assertEqual(road, [[x, y, 0] for x in range(-10, 10, 5) for y in (-6, -3)])
        for k, c in self.plan["cameras"].items():
            with Image.open(OUT / (k + ".png")) as im:
                self.assertEqual(list(im.size), c["size"])
                im.verify()

    def test_relocated_cast(self):
        with TemporaryDirectory() as tmp:
            for name in ("saigon.blend", "street-library.blend"):
                shutil.copyfile(OUT / name, Path(tmp) / name)
            bpy.ops.wm.open_mainfile(
                filepath=str(Path(tmp) / "saigon.blend"), use_scripts=False
            )
            self.assertEqual(
                [lib.filepath for lib in bpy.data.libraries], ["//street-library.blend"]
            )
            self.assertFalse(any(g.is_missing for g in bpy.data.collections))
            self.assertEqual(len(bpy.data.collections["Sockets"].objects), 9)
            self.assertEqual(len(bpy.data.collections["Temporary facades"].objects), 3)
            for key in self.plan["cameras"]:
                self.assertEqual(bpy.data.objects[key].data.type, "ORTHO")
            actors = bpy.data.collections["Scale • Vy & Minh"].objects
            self.assertEqual(set(actors.keys()), {"vy", "minh"})
            dg = bpy.context.evaluated_depsgraph_get()
            for actor in actors:
                lo = float("inf")
                for item in dg.object_instances:
                    if not item.is_instance or item.parent.original != actor:
                        continue
                    ob = item.object
                    if ob.type not in {"MESH", "CURVE"}:
                        continue
                    mesh = ob.to_mesh()
                    for v in mesh.vertices:
                        lo = min(lo, (item.matrix_world @ v.co).z)
                    ob.to_mesh_clear()
                self.assertAlmostEqual(lo, RISE, delta=0.001)
                self.assertEqual(
                    actor["heightCm"], actor.instance_collection["heightCm"]
                )


if __name__ == "__main__":
    unittest.main()
