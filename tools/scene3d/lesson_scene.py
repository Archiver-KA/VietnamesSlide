"""Dress one lesson scene and export its plate and its cast still.

A file in assets/source/world-v1/scenes is named after the curriculum scene.
Every shot is named after the lesson that uses it, so nothing is invented here:
the cast comes from the casting plan and is checked against it.
"""

import argparse
from pathlib import Path

import bpy
from contract import digest, read, require
from film_set import GROUND, Stage, check, contacts, crossings, solids
from kit import ROOT, WORLD
from people import catalog
from room_library import write_json
from shapes import Model
from studio import link
from world_kit import inventories

SCENES = WORLD / "scenes"
CASTING = ROOT / "content/sources/13c_scene_cast.json"


def performers(node):
    """Everyone the casting plan allows in a lesson, in any session."""
    found = set(node["cast"].values())
    for session in node.get("sessions", {}).values():
        found |= set(session.get("cast", {}).values()) | set(session.get("extras", {}))
    return found | set(node.get("extras", {}))


def verify(key, plan, catalogs, nodes):
    require(plan["id"] == key, "scene ID must match its file: " + key)
    check(plan, catalogs, set(catalog()), set(nodes))
    for shot in plan["shots"]:
        node = nodes.get(shot["id"])
        require(node and node["scene"] == key, "lesson scene: " + shot["id"])
        for c in shot["cast"]:
            if c["actor"] not in performers(node):
                require(c.get("extra"), f"{c['actor']} is not cast in {shot['id']}")


class Room(Stage):
    def terrain(self):
        """A plain base. Everything recognisable comes from the libraries."""
        plan = self.plan
        base = plan["base"]
        m = Model(self.group("Set.ground"))
        (w, d), (x, y) = base["size"], base.get("at", (0, 0))
        m.box("Base", (x, y, -0.11), (w, d, 0.22), base["color"], 0.05)
        m.box("Studio", (x, y, -0.3), (260, 260, 0.1), plan["backdrop"], 0)
        light = plan.get("light", "day")
        require(light in ("day", "indoor", "evening"), "light")
        if light != "day":
            dim = {"indoor": 0.62, "evening": 0.3}[light]
            for o in self.scene.objects:
                if o.type == "LIGHT":
                    o.data.energy *= dim
        for x, y, z, *power in plan.get("lamps", []):
            data = bpy.data.lights.new("Lamp", "AREA")
            data.energy = power[0] if power else 60
            data.color, data.size = (1, 0.88, 0.7), 1.4
            link(self.scene.collection, "Lamp", data, (x, y, z))


def produce(folder, plan, *, only=None, draft=False, inspect=False):
    folder.mkdir(parents=True, exist_ok=True)
    stage = Room(plan)
    stage.dress()
    if draft:
        stage.scene.cycles.samples = 5
        stage.scene.render.resolution_percentage = 55
    report = {}
    for shot in plan["shots"]:
        key = shot["id"]
        if only and key not in only:
            continue
        cast = stage.act(shot["cast"], key)
        stage.frame(shot, key, key)
        bpy.context.view_layer.update()
        others = {
            o.name for _, g in stage.casts if g.name != "Cast." + key for o in g.objects
        }
        shapes = solids(others)
        touching = crossings(stage, shot, shapes)
        if inspect:
            items = set(plan["items"]) & shapes.keys()
            walls = {n: v for n, v in shapes.items() if not GROUND.match(n)}
            print("CAST", key, touching)
            print("ITEMS", key, contacts(walls, items & walls.keys(), 12))
            continue
        stage.shoot(folder / (key + ".webp"))
        if not draft:
            for _, group in stage.casts:
                group.hide_render = True
            stage.shoot(folder / (key + "-plate.webp"))
        report[key] = {
            "scene": plan["id"],
            "source": digest(SCENES / (plan["id"] + ".json")),
            "cast": cast,
            "contacts": touching,
        }
    if report:
        write_json(folder / (plan["id"] + ".json"), report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("scene", help="Curriculum scene ID")
    parser.add_argument("--only", nargs="+", help="Lesson IDs")
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--inspect", action="store_true", help="Print contacts only")
    args = parser.parse_args()
    plan = read(SCENES / (args.scene + ".json"))
    verify(args.scene, plan, inventories(), read(CASTING))
    produce(
        args.folder.resolve(),
        plan,
        only=args.only,
        draft=args.draft,
        inspect=args.inspect,
    )


if __name__ == "__main__":
    main()
