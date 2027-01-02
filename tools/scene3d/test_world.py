"""World libraries, anchors, venues and the linked Saigon film set."""

import copy
import shutil
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import bpy
import world
from contract import digest, read
from film_set import GROUND, SETS, apart, check, solids
from kit import measure
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from people import catalog
from PIL import Image
from world_kit import FAMILIES, LAYERS, REFERENCE, inventories, parse, record, venues

SET = REFERENCE / "saigon-set"
COUNTS = {"sidewalk": (40, 60), "house": (40, 70), "vehicle": (10, 15)}


def visitor(x, y):
    """A standing volume 0.8 m wide, clear of the paving and 1.7 m tall."""
    half = 0.4
    points = [
        Vector((x + a * half, y + b * half, z))
        for z in (0.34, 1.85)
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))
    ]
    faces = [(0, 1, 2, 3), (4, 5, 6, 7)]
    faces += [(i, (i + 1) % 4, (i + 1) % 4 + 4, i + 4) for i in range(4)]
    box = [list(points[0]), list(points[6])]
    return box, BVHTree.FromPolygons(points, faces)


class WorldTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogs = inventories()
        cls.plan = read(SETS / "saigon.json")
        cls.nodes = set(read(world.CONTENT / "13c_scene_cast.json"))

    def test_index(self):
        index = world.compile_index()
        self.assertEqual(index, read(world.INDEX), "run world.py --sync")
        words, props = world.curriculum()
        known = {uid for terms in words.values() for uid, _ in terms}
        for ref, item in index.items():
            learning = item["learning"]
            self.assertLessEqual(set(learning["vocabularyIds"]), known, ref)
            self.assertLessEqual(set(learning["lessonIds"]), self.nodes, ref)
            self.assertLessEqual(set(learning["propIds"]), props.keys(), ref)
            self.assertTrue(all(v >= 0 for v in item["dimensionsMm"]), ref)
        for family, (low, high) in COUNTS.items():
            self.assertTrue(low <= len(self.catalogs[family]) <= high, family)

    def test_native(self):
        for family in COUNTS:
            path = REFERENCE.joinpath(*FAMILIES[family])
            bpy.ops.wm.open_mainfile(filepath=str(path), use_scripts=False)
            deps = bpy.context.evaluated_depsgraph_get()
            for key, item in self.catalogs[family].items():
                g = bpy.data.collections[item["collection"]]
                self.assertIsNotNone(g.asset_data, key)
                low, high = measure(g, deps)
                for found, expected in zip((low, high), item["bounds"], strict=True):
                    for a, b in zip(found, expected, strict=True):
                        self.assertAlmostEqual(a, b, delta=2e-3, msg=key)

    def test_anchors(self):
        for key, item in self.catalogs["vehicle"].items():
            anchors = item["anchors"]
            low, high = item["bounds"]
            for name, p in anchors.items():
                for i in range(3):
                    self.assertTrue(
                        low[i] - 0.35 <= p[i] <= high[i] + 0.35, (key, name)
                    )
            if "grip_left" in anchors:
                self.assertIn("seat", anchors, key)
                left, right = anchors["grip_left"], anchors["grip_right"]
                self.assertAlmostEqual(left[0], -right[0], places=3, msg=key)
                self.assertEqual(left[1:], right[1:], key)
        fits = read(REFERENCE / "sidewalk-v1/fits.json")
        self.assertEqual(set(fits), set(catalog()))
        for person, seats in fits.items():
            self.assertEqual(len(seats), 9, person)
            for chair, fit in seats.items():
                self.assertLess(fit["drop"], 0.1, (person, chair))

    def test_contract(self):
        people = set(catalog())
        check(self.plan, self.catalogs, people, self.nodes)
        for path, value in (
            (("items", "cub", 0), "vehicle.rocket"),
            (("venues", "cafe", "at"), [0, 0]),
            (("shots", 0, "lessons", 0), "node_unknown"),
            (("shots", 0, "cast", 0, "pose"), "fly"),
            (("shots", 0, "hide", 0), "missing"),
            (("shots", 1, "cast", 0, "seat"), "missing"),
        ):
            broken = copy.deepcopy(self.plan)
            target = broken
            for step in path[:-1]:
                target = target[step]
            target[path[-1]] = value
            with self.assertRaises(ValueError, msg=path):
                check(broken, self.catalogs, people, self.nodes)

    def test_venues(self):
        recipes = venues()
        self.assertEqual(len(recipes), 7)
        for key, v in recipes.items():
            self.assertTrue(v["shell"] and v["inside"] and v["front"], key)
            for layer in LAYERS:
                for row in v[layer]:
                    record(self.catalogs, parse(row)[0])

    def test_walkway(self):
        """A 0.8 m wide visitor can walk from the left edge to the dropped curb."""
        bpy.ops.wm.open_mainfile(
            filepath=str(SET / "saigon-set.blend"), use_scripts=False
        )
        shapes = [
            shape
            for name, shape in solids().items()
            if not GROUND.match(name) and not name.startswith("overview.")
        ]
        step = 0.1

        def free(i, j):
            box, body = visitor(i * step, j * step)
            return not any(
                not apart(box, other) and body.overlap(tree) for other, tree in shapes
            )

        queue = [(-92, j) for j in range(6, 27) if free(-92, j)]
        self.assertTrue(queue, "left entrance is blocked")
        seen = set(queue)
        while queue:
            i, j = queue.pop()
            for near in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                inside = -92 <= near[0] <= 25 and 5 <= near[1] <= 26
                if inside and near not in seen and free(*near):
                    seen.add(near)
                    queue.append(near)
        furthest = max(i for i, _ in seen) * step
        self.assertTrue((10, 5) in seen, f"blocked at X = {furthest:.1f}")

    def test_stills(self):
        report = read(SET / "shots.json")
        self.assertEqual(report["source"], digest(SETS / "saigon.json"))
        shots = {"overview": self.plan["overview"]} | {
            s["id"]: s for s in self.plan["shots"]
        }
        self.assertEqual(list(report["shots"]), list(shots))
        self.assertEqual(len(shots), 11)
        for key, shot in shots.items():
            self.assertEqual(report["shots"][key]["contacts"], {}, key)
            with Image.open(SET / (key + ".webp")) as im:
                self.assertEqual(list(im.size), shot["camera"]["size"])
                im.load()

    def test_relocated(self):
        """The set reopens from a moved folder beside its five libraries."""
        with TemporaryDirectory() as d:
            for folder, blend in FAMILIES.values():
                (Path(d) / folder).mkdir()
                shutil.copy(REFERENCE / folder / blend, Path(d) / folder)
            (Path(d) / SET.name).mkdir()
            target = Path(d) / SET.name / "saigon-set.blend"
            shutil.copy(SET / "saigon-set.blend", target)
            bpy.ops.wm.open_mainfile(filepath=str(target), use_scripts=False)
            self.assertEqual(
                {lib.filepath.replace("\\", "/") for lib in bpy.data.libraries},
                {f"//../{folder}/{blend}" for folder, blend in FAMILIES.values()},
            )
            self.assertFalse(any(lib.is_missing for lib in bpy.data.libraries))
            scene = bpy.context.scene
            for name, row in self.plan["items"].items():
                ref, at, _, _ = parse(row)
                o = scene.objects[name]
                self.assertLess((o.location - at).length, 1e-5, name)
                self.assertEqual(
                    o.instance_collection.name,
                    record(self.catalogs, ref)["collection"],
                )
                self.assertTrue(len(o.instance_collection.all_objects), name)
            for shot in ["overview", *(s["id"] for s in self.plan["shots"])]:
                self.assertEqual(scene.objects["Shot." + shot].data.type, "ORTHO")


if __name__ == "__main__":
    unittest.main()
