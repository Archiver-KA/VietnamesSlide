"""Phase 22 · Build a linked film set, its overview and every lesson shot.

The set file owns placement, cast and cameras. Model libraries own geometry.
Nothing here edits lesson text: `lessons` only points at existing nodes, and
`practice` marks nodes that need syllabus approval before they use this set.
"""

import argparse
import random
import re
from math import radians
from pathlib import Path

import bpy
from contract import digest, number, read, require
from ensemble import setup
from house import aim, interior_light, outdoor
from kit import ROOT, WORLD, clay
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from PIL import Image
from posed import POSES, place, posed, rider
from room_library import write_json
from room_scenes import save
from shapes import Model
from street import foundation, layout
from street_parts import RISE
from studio import link
from world_kit import LAYERS, World, inventories, parse, record, venues

SETS = WORLD / "sets"
GROUND = re.compile(r"street\.|.*\.house\.base_")
PLANTED = [
    ("bed_" + k, t)
    for k, t in (
        ("me", "cay_me"),
        ("alley", "tree_alley"),
        ("corner", "tree_corner"),
        ("left", "tree_left"),
        ("mid", "tree_mid"),
        ("right", "tree_right"),
    )
]
CAMERA = {"target", "yaw", "pitch", "span", "size"}


def check(plan, catalogs, people, nodes):
    """Reject unknown IDs and impossible references before opening Blender data."""
    recipes = venues()
    raised = plan.get("venues", {})
    for key, v in raised.items():
        require(key in recipes and len(v["at"]) == 3, "venue: " + key)
        refs = {r[0] for layer in LAYERS for r in recipes[key][layer]}
        require(set(v.get("skip", [])) <= refs, "skip: " + key)
    items = plan["items"]
    for row in items.values():
        record(catalogs, parse(row)[0])
    ids = [s["id"] for s in plan["shots"]]
    require(len(ids) == len(set(ids)), "duplicate shot")
    for shot in [*filter(None, [plan.get("overview")]), *plan["shots"]]:
        cam = shot["camera"]
        require(set(cam) == CAMERA and cam["span"] > 0, "camera")
        require(all(map(number, [*cam["target"], cam["yaw"], cam["pitch"]])), "camera")
        actors = [c["actor"] for c in shot["cast"]]
        require(len(actors) == len(set(actors)) and set(actors) <= people, "cast")
        for c in shot["cast"]:
            require(sum(k in c for k in ("at", "seat", "on")) == 1, "one support")
            require("on" in c or c["pose"] in POSES, "pose")
            for k in ("seat", "on"):
                require(k not in c or c[k] in items, "support")
            if "prop" in c:
                record(catalogs, c["prop"][0])
        for node in shot.get("lessons", []) + shot.get("practice", []):
            require(node in nodes, "unknown lesson: " + node)
        for name in shot.get("hide", []):
            head = name.partition(".")[0]
            require(name in items or head in raised, "hide: " + name)


class Stage:
    def __init__(self, plan):
        self.plan = plan
        self.scene = scene = setup()
        scene.name = "Easy Viet • " + plan["name"]
        scene.unit_settings.system = "METRIC"
        outdoor(scene)
        scene.render.image_settings.color_mode = "RGB"
        scene.cycles.samples = 14
        scene.cycles.max_bounces = 3
        self.world = World(scene)
        self.casts = []
        self.hidden = []

    def group(self, name):
        g = bpy.data.collections.new(name)
        self.scene.collection.children.link(g)
        return g

    def terrain(self):
        """Paving, road and kerbs of the Saigon corner."""
        world = self.world
        ground = self.group("Set.ground")
        foundation(Model(ground))

        def put(key, x, y, yaw=0, z=None):
            mount = world.catalogs["street"][key]["mount"]
            z = (RISE if mount == "walk" else 0) if z is None else z
            world.put(ground, "street." + key, (x, y, z), yaw)

        layout(put)

    def dress(self):
        world, plan = self.world, self.plan
        self.terrain()
        self.venues = {}
        recipes = venues()
        for key, v in plan.get("venues", {}).items():
            skip = set(v.get("skip", []))
            spec = {
                layer: [r for r in recipes[key][layer] if r[0] not in skip]
                for layer in LAYERS
            }
            self.venues[key] = world.erect(key, spec, v["at"])
            interior_light(self.scene, v["at"][0], 4.3, 2.9)
        dressing = self.group("Set.items")
        world.load([row[0] for row in plan["items"].values()])
        self.items = {}
        for key, row in plan["items"].items():
            ref, at, yaw, paint = parse(row)
            self.items[key] = world.put(dressing, ref, at, yaw, paint, name=key)

    def support(self, name):
        row = self.plan["items"][name]
        ref, at, yaw, _ = parse(row)
        return ref, at, radians(yaw)

    def act(self, cast, label):
        """Bake one frame of every person against its real chair or vehicle."""
        group = self.group("Cast." + label)
        report = {}
        for c in cast:
            key = c["actor"]
            options = {k: c[k] for k in ("outfit", "look", "turn") if k in c}
            if "on" in c:
                ref, base, yaw = self.support(c["on"])
                rec = record(self.world.catalogs, ref)
                person, offset = rider(self.scene, key, rec, **options)
                at = base + Matrix.Rotation(yaw, 3, "Z") @ offset
            elif "seat" in c:
                ref, base, yaw = self.support(c["seat"])
                rec = record(self.world.catalogs, ref)
                low, high = map(Vector, rec["bounds"])
                size = (high.x - low.x, 0.37, rec["anchors"]["seat"][2])
                person = posed(self.scene, key, c["pose"], seat=size, **options)
                # Keep the front edge behind the knees, as phase 16 does.
                back = size[1] / 2 - 0.066 * person.body.height
                at = base + Matrix.Rotation(yaw, 3, "Z") @ Vector((0, -back, 0))
            else:
                at, yaw = Vector(c["at"]), radians(c["yaw"])
                person = posed(self.scene, key, c["pose"], **options)
            o, _ = place(self.scene, person, at, yaw)
            o.name = f"{label}.{key}"
            group.objects.link(o)
            self.scene.collection.objects.unlink(o)
            o.instance_collection.name = f"EV.{label}.{key}"
            report[key] = {
                "at": [round(v, 4) for v in o.location],
                "yaw": round(yaw, 4),
                "hipDrop": round(person.drop, 4),
                "feetAboveSupport": round(person.lift, 4),
            }
            if "prop" in c:
                self.hand(group, o, person, c["prop"], label)
            if "helmet" in c:
                self.protect(group, o, person, c["helmet"], label)
        self.casts.append((label, group))
        return report

    def hand(self, group, actor, person, spec, label):
        """Hang the prop's own grip anchor in the palm and keep it upright."""
        ref, side, *turn = spec
        rec = record(self.world.catalogs, ref)
        h = person.body.height
        wrist = person.sockets[side].translation
        palm = wrist + Vector((-side * 0.034, -0.05, 0)) * h
        grip = Vector(rec.get("anchors", {}).get("grip", (0, 0, 0.03)))
        o = self.world.put(group, ref, (0, 0, 0), name=f"{label}.{ref}")
        o.matrix_world = (
            actor.matrix_world
            @ Matrix.Translation(palm)
            @ Matrix.Rotation(radians(turn[0] if turn else 0), 4, "Z")
            @ Matrix.Translation(-grip)
        )

    def protect(self, group, actor, person, paint, label):
        b = person.body
        rec = record(self.world.catalogs, "vehicle.helmet")
        low, high = map(Vector, rec["bounds"])
        scale = 2.6 * b.r * b.height / (high.x - low.x)
        o = self.world.put(
            group, "vehicle.helmet", (0, 0, 0), paint=paint, name=label + ".helmet"
        )
        crown = Vector((0, 0.012, person.head - 0.035 * b.height))
        o.matrix_world = (
            actor.matrix_world @ Matrix.Translation(crown) @ Matrix.Scale(scale, 4)
        )

    def rain(self, target):
        """Soft streaks between the awning and the kerb, with small splashes."""
        group = self.group("Weather")
        m = Model(group)
        dice = random.Random(19)
        mat, shader = clay("Rain", "D9F1F6", 0.3)
        shader.inputs["Alpha"].default_value = 0.62
        for _ in range(190):
            x = target[0] + dice.uniform(-3.4, 3.4)
            y = dice.uniform(-0.3, 1.25)
            z = dice.uniform(0.4, 4.2)
            o = m.rod("Rain", (x, y, z), (x - 0.03, y, z + 0.2), 0.0065, "D9F1F6")
            o.data.materials.clear()
            o.data.materials.append(mat)
        for _ in range(40):
            x = target[0] + dice.uniform(-3.2, 3.2)
            y = dice.uniform(0.15, 1.2)
            o = m.ring(
                "Splash", (x, y, RISE + 0.03), dice.uniform(0.03, 0.06), 0.005, "D9F1F6"
            )
            o.data.materials.clear()
            o.data.materials.append(mat)
        return group

    def frame(self, shot, label, cast):
        scene = self.scene
        for o in self.hidden:
            o.hide_render = False
        self.hidden = []
        for name, group in self.casts:
            group.hide_render = name != cast
        for name in shot.get("hide", []):
            head, _, ref = name.partition(".")
            if name in self.items:
                found = [self.items[name]]
            elif ref in LAYERS:
                found = [self.venues[head][ref]]
            else:
                found = [
                    o
                    for g in self.venues[head].values()
                    for o in g.objects
                    if o.name.startswith(name)
                ]
            require(found, "nothing to hide: " + name)
            self.hidden += found
        # Dressing on the camera side of `near` steps out of this shot.
        near = shot.get("near", -99)
        self.hidden += [o for o in self.items.values() if o.location.y < near]
        for o in self.hidden:
            o.hide_render = True
        c = shot["camera"]
        aim(scene, c["target"], c["span"], c["size"], c["pitch"], c["yaw"])

    def shoot(self, path, quality=90):
        scene = self.scene
        raw = path.with_suffix(".png")
        scene.render.filepath = str(raw)
        bpy.ops.render.render(write_still=True)
        with Image.open(raw) as picture:
            picture.convert("RGB").save(path, quality=quality, method=6)
        raw.unlink()


def solids(skip=()):
    """Evaluated world geometry of every visible placement, by object name."""
    groups = {}
    for item in bpy.context.evaluated_depsgraph_get().object_instances:
        if not item.is_instance or item.object.type not in {"MESH", "CURVE"}:
            continue
        owner = item.parent.original
        if owner.hide_render or owner.name in skip:
            continue
        points, faces = groups.setdefault(owner.name, ([], []))
        start = len(points)
        mesh = item.object.to_mesh()
        matrix = item.matrix_world.copy()
        points.extend(matrix @ v.co for v in mesh.vertices)
        faces.extend([start + i for i in p.vertices] for p in mesh.polygons)
        item.object.to_mesh_clear()
    result = {}
    for name, (points, faces) in groups.items():
        box = [[f(p[i] for p in points) for i in range(3)] for f in (min, max)]
        result[name] = (box, BVHTree.FromPolygons(points, faces))
    return result


def apart(a, b):
    return any(a[1][i] < b[0][i] or b[1][i] < a[0][i] for i in range(3))


def contacts(shapes, subjects, limit=0):
    """Pairs whose surfaces cross, with the number of crossing faces."""
    found = {}
    names = sorted(shapes)
    for a in sorted(subjects):
        for b in names:
            if b == a or (b in subjects and b < a) or apart(shapes[a][0], shapes[b][0]):
                continue
            n = len(shapes[a][1].overlap(shapes[b][1]))
            if n > limit:
                found[a + " | " + b] = n
    return found


def crossings(stage, shot, shapes):
    """Unplanned contacts. Ground, a person's own support and props may touch."""
    key = shot["id"]
    allowed = set()
    for c in shot["cast"]:
        person = f"{key}.{c['actor']}"
        allowed |= {(person, c.get("seat")), (person, c.get("on"))}
        if "prop" in c:
            allowed.add((person, f"{key}.{c['prop'][0]}"))
        if "helmet" in c:
            allowed.add((person, key + ".helmet"))
    subjects = {n for n in shapes if n.startswith(key + ".")}
    if key == "overview":
        subjects |= set(stage.plan["items"]) & shapes.keys()
        for bed, tree in PLANTED:
            allowed.add((bed, tree))
        allowed |= {("pole_a", "wires"), ("pole_b", "wires")}
    shapes = {n: v for n, v in shapes.items() if not GROUND.match(n)}
    return {
        pair: n
        for pair, n in contacts(shapes, subjects & shapes.keys()).items()
        if not {tuple(pair.split(" | ")), tuple(pair.split(" | ")[::-1])} & allowed
    }


def camera_marks(stage):
    """Keep one named camera per shot inside the editable set file."""
    scene = stage.scene
    main = scene.camera
    for shot in [dict(stage.plan["overview"], id="overview"), *stage.plan["shots"]]:
        c = shot["camera"]
        cam = link(scene.collection, "Shot." + shot["id"], main.data.copy(), (0, 0, 0))
        scene.camera = cam
        aim(scene, c["target"], c["span"], c["size"], c["pitch"], c["yaw"])
    scene.camera = scene.objects["Shot.overview"]


def produce(folder, plan, only=None, draft=False, inspect=False):
    folder.mkdir(parents=True, exist_ok=True)
    stage = Stage(plan)
    stage.dress()
    if draft:
        stage.scene.cycles.samples = 5
        stage.scene.render.resolution_percentage = 60
    report = {}
    for shot in [dict(plan["overview"], id="overview"), *plan["shots"]]:
        key = shot["id"]
        if only and key not in only:
            continue
        cast = stage.act(shot["cast"], key)
        weather = stage.rain(shot["camera"]["target"]) if shot.get("rain") else None
        stage.frame(shot, key, key)
        bpy.context.view_layer.update()
        others = {
            o.name for _, g in stage.casts if g.name != "Cast." + key for o in g.objects
        }
        touching = crossings(stage, shot, solids(others))
        if inspect:
            print("CONTACTS", key, touching)
            continue
        if key == "overview":
            # The editable set opens with its overview cast already in place.
            write_json(folder / "placements.json", stage.world.records)
            main = stage.scene.camera
            camera_marks(stage)
            save(folder, plan["id"] + "-set", stage.scene)
            stage.scene.camera = main
            stage.frame(shot, key, key)
        stage.shoot(folder / (key + ".webp"))
        if weather:
            weather.hide_render = True
        report[key] = {
            k: shot[k] for k in ("name", "place", "lessons", "practice") if k in shot
        }
        report[key] |= {"cast": cast, "contacts": touching}
    if not only and not inspect:
        source = digest(SETS / (plan["id"] + ".json"))
        write_json(folder / "shots.json", {"source": source, "shots": report})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--set", default="saigon")
    parser.add_argument("--only", nargs="+", help="Render selected shots")
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--inspect", action="store_true", help="Print contacts only")
    args = parser.parse_args()
    from people import catalog

    plan = read(SETS / (args.set + ".json"))
    nodes = read(ROOT / "content/sources/13c_scene_cast.json")
    check(plan, inventories(), set(catalog()), set(nodes))
    produce(args.folder.resolve(), plan, args.only, args.draft, args.inspect)


if __name__ == "__main__":
    main()
