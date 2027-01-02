"""Offline shared-theme, film-set scheduling and focused task contracts."""

import json
import unittest
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from scene_plan import ROOT, build, export
from studio_plan.backlot import REF, SOURCE, brief, compile_sets, production, read
from studio_plan.starter import starter


class StudioTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs, cls.files, cls.reports = build()
        cls.plan = production(cls.docs, cls.reports)

    def test_each_lesson_once_and_changes_reconstruct_full_prop_list(self):
        seen = set()
        for stage in self.plan["stages"]:
            last = set()
            for shot in stage["takes"]:
                key = shot["node"]
                self.assertNotIn(key, seen)
                seen.add(key)
                node = self.docs[key]["node"]
                self.assertEqual(node["sceneAssetId"], shot["scene"])
                current = set(node["propAssetIds"])
                self.assertEqual(sorted(last - current), shot["remove"])
                self.assertEqual(sorted(last & current), shot["keep"])
                self.assertEqual(sorted(current - last), shot["add"])
                for prop in current:
                    self.assertIn(stage["id"], self.plan["propStages"][prop])
                last = current
        self.assertEqual(seen, set(self.docs))
        self.assertTrue(all(self.plan["propStages"].values()))
        self.assertEqual(len(self.plan["parts"]), 24)

    def test_bad_set_or_unassigned_scene(self):
        src = read(SOURCE / "backlot.json")
        for edit in (
            lambda s: s[0].update(sample="unknown"),
            lambda s: s[0]["kit"].append("missing"),
            lambda s: s[0]["scenes"].popitem(),
            lambda s: s[1]["scenes"].update(s[0]["scenes"]),
            lambda s: s[1].update(id=s[0]["id"]),
        ):
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                changed = deepcopy(src)
                edit(changed)
                compile_sets(
                    self.docs, changed, self.plan["parts"], self.plan["samples"]
                )

    def test_focused_task_and_solo_starters(self):
        def find(key):
            return brief(self.plan, self.reports, key)

        self.assertEqual(find("vy")["fit"]["actor"], "vy")
        self.assertEqual(find("chair")["collection"], "EV.Room.chair")
        self.assertEqual(find("EV.Street.bed")["mount"], "walk")
        with self.assertRaises(ValueError):
            find("EV.Street.missing")
        plant = find("EV.Flora.me_1")
        self.assertEqual(plant["mount"], "soil")
        self.assertTrue(plant["library"].endswith("/flora-library.blend"))
        with self.assertRaises(ValueError):
            find("EV.Flora.missing")
        self.assertIn("cafe", find("prop_chair")["stages"])
        self.assertIn("scene_cafe_counter", find("cafe")["scenes"])
        self.assertEqual(len(find("scene_sg_sidewalk_cafe")["lessons"]), 2)
        with self.assertRaises(ValueError):
            find("node_sg_l1_cafe_intro/P999")
        with self.assertRaises(ValueError):
            starter(find("vy"))
        task = find("node_sg_l1_cafe_intro/P002")
        self.assertEqual(task["heightCm"], {"minh": 174, "hanh": 160, "vy": 167})
        self.assertEqual(task["focus"]["id"], "prop_chair")
        self.assertLess(len(json.dumps(task, ensure_ascii=False)), 1200)
        cfg = starter(task)
        self.assertEqual(
            [s["actor"]["id"] for s in cfg["sets"].values()], list(task["heightCm"])
        )
        self.assertEqual(len(cfg["render"]), 3)
        preset = read(SOURCE / "room-batch.json")["sets"]["lotus"]
        for s in cfg["sets"].values():
            self.assertEqual(s["actor"]["at"], preset["actor"]["at"])
            self.assertEqual(s["add"], preset["add"])

    def test_offline_bundle_and_theme(self):
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "export"
            export(target, self.docs, self.files, self.reports)
            self.assertEqual(read(target / "studio.json"), self.plan)
            self.assertEqual(len((target / "changes.csv").read_text().splitlines()), 51)
            html = (target / "index.html").read_text()
            for content in (html, (REF / "seated-v1/index.html").read_text()):
                self.assertIn((ROOT / "packages/ui/src/theme.css").read_text(), content)
                self.assertIn((ROOT / "tools/studio/controls.css").read_text(), content)
            for placeholder in ("/*DATA*/", "/*SCRIPT*/", "/*STYLE*/", "<script src="):
                self.assertNotIn(placeholder, html)
            self.assertEqual(html.count("data:image/webp;base64,"), 11 + 3 * 2 * 3)
            self.assertEqual(html.count("data:image/png;base64,"), 11)


if __name__ == "__main__":
    unittest.main()
