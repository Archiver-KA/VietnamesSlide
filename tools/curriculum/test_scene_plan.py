import unittest
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from scene_plan import ASSETS, DRAFT, ROOT, SOURCE, VOICE, build, export, load, project


class ScenePlanTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.docs, cls.files, cls.reports = build()
        cls.people = {p["id"]: p for p in load(ASSETS / "source/studio-v1/people.json")}

    def test_sync(self):
        for path, text in self.files.items():
            self.assertEqual(path.read_text(), text, path.name)
        self.assertEqual(len(self.docs), 51)
        self.assertEqual(len(self.reports["sessions.csv"]), 583)
        self.assertEqual(len(self.reports["dialogue.csv"]), 3337)
        self.assertEqual(
            len(self.reports["props.csv"]), len(load(SOURCE / "13d_prop_briefs.json"))
        )
        self.assertEqual(
            set(self.people),
            {a["id"] for a in self.reports["cast.csv"] if a["sessions"]},
        )

    def test_drafts_preserve_assessment_and_vocabulary(self):
        seen = 0
        for key, doc in self.docs.items():
            src = load(ROOT / "content/lessons/nodes" / (key + ".json"))
            self.assertEqual(doc["status"], DRAFT)
            for before, after in zip(src["sessions"], doc["sessions"], strict=True):
                self.assertEqual(before["newVocabIds"], after["newVocabIds"])
                self.assertEqual(before["id"], after["id"])
                for a, b in zip(before["slides"], after["slides"], strict=True):
                    seen += 1
                    for k in (
                        "id",
                        "type",
                        "vocabRefs",
                        "maxPoints",
                        "penaltyOnRetry",
                        "audio",
                    ):
                        self.assertEqual(a.get(k), b.get(k))
                    self.assertEqual(
                        (a.get("interaction") or {}).get("correctOptionId"),
                        (b.get("interaction") or {}).get("correctOptionId"),
                    )
                    self.assertEqual(len(a["dialogue"]), len(b["dialogue"]))
                    ids = {p["id"] for p in b["visual"]["characters"]}
                    self.assertTrue(ids <= self.people.keys() | {VOICE})
                    self.assertTrue(all(d["speakerId"] in ids for d in b["dialogue"]))
                    self.assertTrue(
                        set(b["visual"]["props"]) <= set(doc["node"]["propAssetIds"])
                    )
        self.assertEqual(seen, 3498)

    def test_speakers_and_names(self):
        lines = self.reports["dialogue.csv"]
        by_text = defaultdict(set)
        for row in lines:
            by_text[row["node"], row["session"], row["text"]].add(row["speaker"])
        self.assertFalse([k for k, v in by_text.items() if len(v) > 1])
        first = [
            r["speaker"]
            for r in lines
            if r["node"] == "node_mt_l3_coconut_candy" and r["slide"] == "P001-S01"
        ]
        self.assertEqual(first, ["minh", "hanh"])
        self.assertIn("Mai mình kể nhé.", str(self.docs["node_life_family_feelings"]))
        self.assertIn(
            "Vy có anh chị em không?", str(self.docs["node_life_family_feelings"])
        )
        for key, doc in self.docs.items():
            self.assertFalse("Alex" in str(doc), key)
        self.assertTrue(
            all(VOICE not in d["node"]["characterAssetIds"] for d in self.docs.values())
        )
        clinic = self.docs["node_sg_l2_clinic_visit"]["sessions"]
        self.assertEqual(
            [
                clinic[i]["slides"][0]["visual"]["characters"][1]["id"]
                for i in [1, 4, 12]
            ],
            ["vy", "son", "hanh"],
        )

    def test_reject_bad_bindings(self):
        key = "node_sg_l1_cafe_intro"
        for edit in (
            lambda p: p["cast"].update(alex="missing"),
            lambda p: p["cast"].update(alex="hanh"),
            lambda p: p.update(also=["prop_missing"]),
            lambda p: p["sessions"].update(P999={}),
            lambda p: p.update(
                turnFix={"P001-S01": {"from": ["alex"], "to": ["alex"]}}
            ),
        ):
            plan = load(SOURCE / "13c_scene_cast.json")[key]
            edit(plan)
            with self.assertRaises(ValueError):
                project(
                    load(ROOT / "content/lessons/nodes" / (key + ".json")),
                    plan,
                    self.people,
                    load(SOURCE / "13d_prop_briefs.json"),
                )

    def test_export_never_replaces_an_existing_directory(self):
        with TemporaryDirectory() as folder, self.assertRaises(ValueError):
            export(Path(folder), self.docs, self.files, self.reports)


if __name__ == "__main__":
    unittest.main()
