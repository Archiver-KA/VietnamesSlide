"""Index every Easy Viet World asset against the existing curriculum.

Standard library only, so one task can look an asset up without Blender.
Links are exact matches to catalogued words and prop IDs. Words without a
catalogue entry are listed as `pendingWords`; they are not curriculum.
"""

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORLD = ROOT / "assets/source/world-v1"
REFERENCE = ROOT / "assets/reference"
INDEX = REFERENCE / "world-v1/index.json"
CONTENT = ROOT / "content/sources"


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def table(name):
    with (CONTENT / name).open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f))


def curriculum():
    words = {}
    for row in table("27_vocabulary_catalog.csv"):
        words.setdefault(row["word_vi"].casefold(), []).append(
            (row["vocab_id"], row["introduced_in_node_id"])
        )
    props = {key: [] for key in read(CONTENT / "13d_prop_briefs.json")}
    for row in table("04_MVP_Content_and_Asset_Matrix.csv"):
        for uid in filter(None, map(str.strip, row["required_prop_assets"].split(";"))):
            props.setdefault(uid, []).append(row["node_id"])
    return words, props


def compile_index():
    words, props = curriculum()
    country = read(WORLD / "standards.json")["country"]
    index = {}
    for family, rule in read(WORLD / "manifest.json").items():
        source = {}
        for name in rule["sources"]:
            for key, spec in read(WORLD / name).items():
                if key in source:
                    raise ValueError(f"Duplicate asset: {family}.{key}")
                source[key] = (name, spec)
        folder = Path(rule["library"]).parent
        if not (REFERENCE / folder / "inventory.json").exists():
            continue
        for key, item in read(REFERENCE / folder / "inventory.json").items():
            # Phase 17 and 18 catalogues predate the learning fields.
            name, spec = source.get(key, (rule["sources"][0], {}))
            unknown = set(spec.get("props", [])) - props.keys()
            if unknown:
                raise ValueError(f"Unknown props in {key}: {sorted(unknown)}")
            if item["collection"] != rule["namespace"] + key:
                raise ValueError(f"Collection mismatch: {family}.{key}")
            hints = spec.get("words", [item["name"]])
            terms = [v for w in hints for v in words.get(w.casefold(), [])]
            low, high = item["bounds"]
            label = item["name"]
            if "variant" in item:
                label += " · " + item["variant"]
            index[f"{family}.{key}"] = {
                "nameVi": label,
                "category": rule["category"],
                "group": spec.get("group", rule["name"]),
                "country": country,
                "collection": item["collection"],
                "library": "assets/reference/" + rule["library"],
                "source": "assets/source/world-v1/" + name,
                "dimensionsMm": [
                    round((b - a) * 1000) for a, b in zip(low, high, strict=True)
                ],
                "components": spec.get("components", []),
                "interactions": spec.get("interactions", []),
                "anchors": sorted(item.get("anchors", {})),
                "learning": {
                    "vocabularyIds": sorted({uid for uid, _ in terms}),
                    "propIds": sorted(spec.get("props", [])),
                    "lessonIds": sorted(
                        {n for p in spec.get("props", []) for n in props[p]}
                        | {node for _, node in terms}
                    ),
                    "pendingWords": sorted(
                        {w for w in spec.get("words", []) if w.casefold() not in words}
                    ),
                },
            }
    return index


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sync", action="store_true", help="Write the index")
    parser.add_argument("--asset", help="Print one asset, such as house.sign_cafe")
    args = parser.parse_args()
    index = compile_index()
    if args.asset:
        if args.asset not in index:
            parser.error("unknown asset: " + args.asset)
        print(json.dumps(index[args.asset], ensure_ascii=False, indent=2))
    if args.sync:
        INDEX.parent.mkdir(parents=True, exist_ok=True)
        INDEX.write_text(
            json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf8"
        )
        links = sum(bool(v["learning"]["vocabularyIds"]) for v in index.values())
        print(f"{len(index)} assets, {links} linked to catalogued words")


if __name__ == "__main__":
    main()
