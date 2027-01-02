"""Bake metric prop studies and individual editable performances in Blender."""

import argparse
from functools import partial
from math import cos, radians, sin
from pathlib import Path

import bpy
from mathutils import Vector

from articulation import fabric_and_hair
from closeup import expression, face_keys, role
from ensemble import camera, setup
from exchange import fit_collar
from gestures import pulse, rotate, solve_limb
from interaction_props import props
from interactions import FRAMES, RADIUS, SOLO, YAW, desk, give, plans, position
from people import build_person, catalog
from rig import SIDES
from shapes import Model


def wrap(obj, b, s):
    """Map each finger ring to a concentric arc around the celadon cup."""
    w = b.arm(s)[2]
    if role(obj) == "Thumb":
        pts = obj.data.splines[0].bezier_points
        for p, a in zip(pts, [0.97, 1.31, 1.78, 2.23, 2.45]):
            p.co = w + Vector(
                (
                    -s * 0.018,
                    RADIUS + 0.010 - (RADIUS + 0.0124) * cos(a),
                    -0.032 + 0.0394 * sin(a),
                )
            )
        return
    key = obj.shape_key_add(name="Wrap", from_mix=False)
    for p in key.data:
        v = p.co - w
        a = (-v.z - 0.032) / (RADIUS + 0.007)
        r = RADIUS + 0.007 - (v.y + 0.017)
        p.co = w + Vector((v.x, RADIUS + 0.010 - r * cos(a), -0.032 - r * sin(a)))
    key.value = 1


def perform(group, rig, b, kind, poses, d, *, poles=None, start=1):
    """Bake `poses` from frame `start`. Film stills use one frame of a later beat."""
    fabric_and_hair(group, b, walking=False)
    fit_collar(group)
    controls = face_keys(group, b)
    fingers = []
    for o in group.objects:
        if role(o) in ("Finger", "Thumb"):
            s = 1 if o.parent_bone.endswith(".L") else -1
            if kind == "tea":
                wrap(o, b, s)
            if role(o) == "Finger":
                if kind == "type" and o["digit"]:
                    arch = o.shape_key_add(name="Arch", from_mix=False)
                    w = b.arm(s)[2]
                    for p in arch.data:
                        p.co.z += 0.0095 * max(0, (-p.co.z + w.z - 0.032) / 0.039) ** 2
                    arch.value = 1
                fingers.append((s, o["digit"], o.data.shape_keys.key_blocks["Curl"]))
    bones = rig.pose.bones
    for f, pose in enumerate(poses, start):
        rotate(
            bones["Head"], f, x=pose.look * 16 + 1, y=1.7 * sin(f * 0.13), z=pose.turn
        )
        expression(
            controls,
            b,
            d,
            f,
            pose.look,
            0.37 + 0.52 * pulse(f, 12, 28, 47),
            pulse(f, 11, 13, 16),
        )
        for s, suffix in SIDES.items():
            g = pose.hands[s]
            solve_limb(
                bones,
                suffix,
                g.wrist,
                poles[s] if poles else Vector((s * 0.55, 0.25, -1)),
                f,
                ("Upper", "Forearm", "Hand"),
                g.rot,
            )
            rotate(bones["Thumb" + suffix], f, x=0 if kind == "tea" else g.thumb)
        for s, i, curl in fingers:
            g = pose.hands[s]
            curl.value = g.curl if i else g.index
            curl.keyframe_insert("value", frame=f)
    rig.animation_data.action.name = rig.name + " • " + kind
    group["rigVersion"] = "full-body-v1"


def tracks(kind, bodies):
    if kind == "give":
        return [
            [give(b, f, 1 - 2 * i, bodies[1 - i]) for f in range(1, FRAMES + 1)]
            for i, b in enumerate(bodies)
        ]
    return [[SOLO[kind](bodies[0], f) for f in range(1, FRAMES + 1)]]


def build(take):
    kind = take["id"]
    cast = catalog()
    bodies = [cast[k] for k in take["actors"]]
    takes = tracks(kind, bodies)
    scene = setup()
    scene.name = take["label"]
    scene.frame_end = FRAMES
    scene.timeline_markers.clear()
    for f, label in take["cues"]:
        scene.timeline_markers.new(label, frame=f)
    props(scene, bodies[0], kind)
    for f, pose in enumerate(takes[0], 1):
        for name, (at, rot) in pose.props.items():
            root = scene.objects[name]
            root.location = at
            root.rotation_quaternion = rot
            root.keyframe_insert("location", frame=f)
            root.keyframe_insert("rotation_quaternion", frame=f)
    for i, b in enumerate(bodies):
        d = 1 - 2 * i if kind == "give" else 0
        g = build_person(
            scene, b, performance=partial(perform, kind=kind, poses=takes[i], d=d)
        )
        Model(scene.collection).instance(
            g, b.person["id"], position(b, d) if d else (0, 0, 0), yaw=d * YAW
        )
        edit = bpy.data.scenes.new("Edit • " + b.person["name"])
        edit.collection.children.link(g)
        edit.frame_end = FRAMES
    h = bodies[0].height
    if kind == "give":
        camera(scene, 1000, 800, 1.74, 1.015, 19)
    else:
        pitch = 32 if kind in ("read", "type") else 20
        angle = {"tea": -19, "sticks": 26, "type": 52, "read": -24}[kind]
        span = (1.153 - desk(bodies[0])) * 1.42
        z = (1.036 + desk(bodies[0])) * 0.5 - 0.014
        camera(scene, 1000, 800, span * h, z * h, pitch)
        cam = scene.camera
        cam.rotation_euler.z = radians(angle)
        cam.location = Vector(
            (0, -0.107 * h, z * h)
        ) + cam.rotation_euler.to_matrix() @ Vector((0, 0, 10))
    scene.render.film_transparent = False
    scene.view_settings.exposure = -0.56
    scene.frame_set(take["still"])
    scene.cycles.samples = 10
    for area in bpy.context.screen.areas:
        if area.type == "VIEW_3D":
            area.spaces.active.region_3d.view_perspective = "CAMERA"
            area.spaces.active.overlay.show_overlays = False
            area.spaces.active.shading.color_type = "MATERIAL"
    return scene


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("actions", nargs="*")
    parser.add_argument("--draft", action="store_true")
    parser.add_argument("--actors", nargs="+")
    args = parser.parse_args()
    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    data = plans()
    for kind in args.actions or data:
        take = data[kind]
        if args.actors:
            if (
                len(args.actions) != 1
                or len(set(args.actors)) != len(take["actors"])
                or len(args.actors) != len(take["actors"])
            ):
                parser.error("choose one take and one distinct id per role")
            take["actors"] = args.actors
        scene = build(take)
        scene.render.filepath = "//" + kind + ".png"
        bpy.ops.wm.save_as_mainfile(
            filepath=str(out / (kind + ".blend")), compress=True
        )
        scene.cycles.samples = 7
        if args.draft:
            scene.cycles.samples = 3
            scene.render.resolution_percentage = 50
        scene.render.filepath = str(out / (kind + ".png"))
        bpy.ops.render.render(write_still=True)
