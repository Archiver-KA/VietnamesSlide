"""Native plant collections, relocated instances and both street sightlines."""

import shutil
import unittest
from math import radians
from pathlib import Path
from tempfile import TemporaryDirectory

import bpy
from contract import digest, read
from flora import CONFIG, rows
from flora_street import PLAN, STREET, validate
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from PIL import Image

OUT = STREET.parent / "flora-v1"


def meshes():
    """Evaluate actual linked geometry, including bevels, in world space."""
    groups = {}
    for item in bpy.context.evaluated_depsgraph_get().object_instances:
        if not item.is_instance or item.object.type not in {"MESH", "CURVE"}:
            continue
        name = item.parent.original.name
        if not name.startswith(
            (
                "Plant.",
                "pole",
                "span",
                "lamp",
                "bus",
                "alley_sign",
                "Screen.",
                "pedestrian",
                "street_sign",
                "vy",
                "minh",
            )
        ):
            continue
        vertices, faces = groups.setdefault(name, ([], []))
        start = len(vertices)
        obj = item.object
        mesh = obj.to_mesh()
        matrix = item.matrix_world.copy()
        vertices.extend(matrix @ v.co for v in mesh.vertices)
        faces.extend([start + i for i in poly.vertices] for poly in mesh.polygons)
        obj.to_mesh_clear()
    return {key: BVHTree.FromPolygons(*data) for key, data in groups.items()}


class FloraTest(unittest.TestCase):
    def setUp(self):
        self.inventory = read(OUT / "inventory.json")
        self.plan = read(PLAN)

    def test_contract(self):
        config = read(CONFIG)
        config["bang"]["variants"][0][1] = -1
        with self.assertRaises(ValueError):
            list(rows(config))
        for change in (
            {"Tree.4": ["unknown", 0]},
            {"Tree.4": ["me_1", True]},
            {"Tree.99": ["me_1", 0]},
        ):
            with self.assertRaises(ValueError):
                validate(self.plan | change, self.inventory, self.plan)

    def test_native(self):
        bpy.ops.wm.open_mainfile(
            filepath=str(OUT / "flora-library.blend"), use_scripts=False
        )
        entries = list(rows(read(CONFIG)))
        self.assertEqual(len(entries), 33)
        self.assertEqual(list(self.inventory), [row[0] for row in entries])
        for uid, key, record, _, variant in entries:
            part = self.inventory[uid]
            self.assertEqual(part["species"], key)
            for field in ("name", "cue", "use"):
                self.assertEqual(part[field], record[field])
            self.assertEqual(part["variant"], variant[0])
            self.assertEqual(part["heightM"], variant[1])
            g = bpy.data.collections["EV.Flora." + uid]
            self.assertEqual(g.name, part["collection"])
            self.assertEqual(g["key"], uid)
            self.assertIsNotNone(g.asset_data)
            self.assertTrue(g.preview.image_size[0])
            corners = [
                o.matrix_world @ Vector(v) for o in g.objects for v in o.bound_box
            ]
            for fn, expected in zip((min, max), part["bounds"], strict=True):
                for i in range(3):
                    self.assertAlmostEqual(
                        fn(v[i] for v in corners), expected[i], delta=1e-5
                    )
            self.assertEqual(part["bounds"][0][2], 0)
            self.assertEqual(part["bounds"][1][2], variant[1])

    def test_scene(self):
        self.assertEqual(
            digest(OUT / "street-library.blend"),
            digest(STREET / "street-library.blend"),
        )
        with TemporaryDirectory() as d:
            for src in OUT.glob("*.blend"):
                shutil.copy(src, d)
            bpy.ops.wm.open_mainfile(
                filepath=str(Path(d) / "saigon-green.blend"), use_scripts=False
            )
            self.assertEqual(
                {lib.filepath for lib in bpy.data.libraries},
                {"//flora-library.blend", "//street-library.blend"},
            )
            self.assertFalse(any(lib.is_missing for lib in bpy.data.libraries))
            scene = bpy.context.scene
            marks = {
                o.name
                for o in bpy.data.collections["Sockets"].objects
                if o.name.startswith("Tree.")
            }
            validate(self.plan, self.inventory, marks)
            self.assertEqual(len(marks), 6)
            records = read(OUT / "plants.json")
            self.assertEqual(set(records), marks)
            for mark, (uid, angle) in self.plan.items():
                o = scene.objects["Plant." + mark]
                self.assertEqual(
                    o.instance_collection.name, self.inventory[uid]["collection"]
                )
                self.assertEqual(o.location, scene.objects[mark].location)
                self.assertEqual(tuple(o.scale), (1, 1, 1))
                self.assertAlmostEqual(o.rotation_euler.z, radians(angle), places=5)
                self.assertEqual(
                    records[mark], {"asset": uid, "at": list(o.location), "yaw": angle}
                )
            solids = meshes()
            trees = {k: solids.pop(k) for k in ["Plant." + m for m in marks]}
            for prefix in ("pole", "span", "lamp", "bus", "Screen.", "vy", "minh"):
                self.assertTrue(any(k.startswith(prefix) for k in solids), prefix)
            for tree, plant in trees.items():
                for name, obstacle in solids.items():
                    self.assertFalse(plant.overlap(obstacle), (tree, name))
            spec = read(STREET / "placements.json")["source"]
            for shot, camera in spec["cameras"].items():
                with Image.open(OUT / (shot + ".png")) as im:
                    self.assertEqual(list(im.size), camera["size"])
                    im.verify()
                cam = scene.objects[shot]
                self.assertEqual(cam.data.type, "ORTHO")
                axis = cam.matrix_world.to_3x3().col[2]
                targets = {
                    "Vy": (-4.48, 1.49, 1.58),
                    "Minh": (-3.17, 1.26, 1.60),
                    "Cà phê": (-4, 2.69, 2.91),
                }
                if shot == "saigon":
                    targets.update(bus=(6.42, -6.6, 2.71), hem=(2.14, 1.18, 2.71))
                for label, point in targets.items():
                    for dx in (-0.15, 0, 0.15):
                        for dz in (-0.13, 0, 0.13):
                            p = Vector(point) + Vector((dx, 0, dz))
                            distance = (cam.location - p).dot(
                                axis
                            ) - cam.data.clip_start
                            self.assertGreater(distance, 0)
                            for tree, plant in trees.items():
                                self.assertIsNone(
                                    plant.ray_cast(p, axis, distance)[0],
                                    (shot, label, tree),
                                )


if __name__ == "__main__":
    unittest.main()
