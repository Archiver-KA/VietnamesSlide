"""Join physical set proposals to lesson and room IDs. No renderer required."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "assets/source/studio-v1"
WORLD = ROOT / "assets/source/world-v1"
REF = ROOT / "assets/reference"


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def compile_sets(docs, stages, inventory, samples):
    """Schedule lessons in stage order, preserving the syllabus order within a scene."""
    by_scene = {}
    for key, doc in docs.items():
        node = doc["node"]
        by_scene.setdefault(node["sceneAssetId"], []).append(key)
    used = set()
    sets = []
    for stage in stages:
        uid = stage["id"]
        kit = stage["kit"]
        if (
            not re.fullmatch("[a-z][a-z0-9_]*", uid)
            or uid in used
            or not stage["name"].strip()
            or not stage["scenes"]
            or stage["sample"] not in samples
            or not kit
            or len(set(kit)) != len(kit)
            or set(kit) - inventory.keys()
        ):
            raise ValueError(f"Invalid stage or kit: {uid}")
        used.add(uid)
        takes = []
        last = set()
        for scene, dressing in stage["scenes"].items():
            if scene not in by_scene or not dressing.strip():
                raise ValueError(f"Duplicate or invalid scene: {scene}")
            for key in by_scene.pop(scene):
                props = set(docs[key]["node"]["propAssetIds"])
                takes.append(
                    {
                        "node": key,
                        "scene": scene,
                        "keep": sorted(last & props),
                        "add": sorted(props - last),
                        "remove": sorted(last - props),
                    }
                )
                last = props
        sets.append(dict(**stage, takes=takes))
    if by_scene:
        raise ValueError(f"Unassigned scenes: {sorted(by_scene)}")
    return sets


def production(docs, reports):
    inventory = read(REF / "rooms-v1/inventory.json")
    samples = read(SOURCE / "room-batch.json")["sets"]
    sets = compile_sets(docs, read(SOURCE / "backlot.json"), inventory, samples)
    reserved = (
        set(inventory)
        | {p["id"] for p in reports["cast.csv"]}
        | {p["id"] for p in reports["props.csv"]}
        | set(docs)
    )
    for stage in sets:
        if stage["id"] in reserved or stage["id"].startswith("scene_"):
            raise ValueError(f"Ambiguous stage ID: {stage['id']}")
    rooms = {
        k: {"title": samples[k]["title"], "layout": samples[k]["layout"]}
        for k in sorted({s["sample"] for s in sets})
    }
    parts = {
        k: {**v, "stages": [s["id"] for s in sets if k in s["kit"]]}
        for k, v in inventory.items()
    }
    props = {}
    for p in reports["props.csv"]:
        nodes = set(p["nodeIds"].split("; "))
        props[p["id"]] = [
            s["id"] for s in sets if any(t["node"] in nodes for t in s["takes"])
        ]
    return {"stages": sets, "samples": rooms, "parts": parts, "propStages": props}


def changes(plan):
    for stage in plan["stages"]:
        previous = ""
        for shot in stage["takes"]:
            yield dict(
                stage=stage["id"],
                previous=previous,
                node=shot["node"],
                scene=shot["scene"],
                dressing=stage["scenes"][shot["scene"]],
                **{k: "; ".join(shot[k]) for k in ("keep", "remove", "add")},
            )
            previous = shot["node"]


def brief(plan, reports, query):
    """Return just one production task for a person, asset, set or lesson session."""
    uid, sep, sid = query.partition("/")
    if not sep:
        for family, rule in read(WORLD / "manifest.json").items():
            if not uid.startswith(rule["namespace"]):
                continue
            key = uid.removeprefix(rule["namespace"])
            library = REF / rule["library"]
            inventory = read(library.with_name("inventory.json"))
            if key not in inventory:
                raise ValueError(f"Unknown {family} asset: {uid}")
            return {
                **inventory[key],
                "library": library.relative_to(ROOT).as_posix(),
                "unit": "m",
                "learning": read(REF / "world-v1/index.json")[f"{family}.{key}"][
                    "learning"
                ],
            }
        if uid in plan["parts"]:
            return plan["parts"][uid]
        for person in reports["cast.csv"]:
            if person["id"] == uid:
                return dict(**person, fit=read(REF / "seated-v1/fits.json")[uid])
        for p in reports["props.csv"]:
            if p["id"] == uid:
                return dict(**p, stages=plan["propStages"][uid])
        for stage in plan["stages"]:
            if stage["id"] == uid:
                return {k: v for k, v in stage.items() if k != "takes"}
            if uid in stage["scenes"]:
                return {
                    "stage": stage["id"],
                    "sample": stage["sample"],
                    "kit": stage["kit"],
                    "scene": uid,
                    "dressing": stage["scenes"][uid],
                    "lessons": [t["node"] for t in stage["takes"] if t["scene"] == uid],
                }
    shot = next(
        (
            r
            for r in reports["sessions.csv"]
            if r["node"] == uid and (not sep or r["session"] == sid)
        ),
        None,
    )
    if not shot:
        raise ValueError(f"Unknown Studio ID or session: {query}")
    take = next(t for t in changes(plan) if t["node"] == uid)
    stage = next(s for s in plan["stages"] if s["id"] == take["stage"])
    cast = {r["id"]: r["heightCm"] for r in reports["cast.csv"]}
    prop = next(p for p in reports["props.csv"] if p["id"] == shot["focus"])
    return dict(
        **take,
        kit=stage["kit"],
        sample=stage["sample"],
        session=shot["session"],
        setting=shot["setting"],
        roles=shot["roles"],
        address=shot["address"],
        heightCm={k: cast[k] for k in shot["actorIds"].split("; ")},
        focus={
            k: prop[k]
            for k in (
                "id",
                "name",
                "anchor",
                "brief",
                "reference",
                "roomBoundsMm",
                "motionStudy",
            )
        },
    )
