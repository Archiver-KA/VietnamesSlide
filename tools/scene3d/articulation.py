"""Optional 19-bone cast. Coordinates in metres per metre of stature."""

from math import cos, pi, radians, sin, tau

from gestures import blink_eyes, ease, pulse, rotate, solve_limb
from mathutils import Quaternion, Vector
from rig import SIDES, attach
from wardrobe import arm, tube

STEPS = 48
SIT = 61
END = 109
GRIP = 0.047
CUP_RADIUS = 0.035


def sleeve(m, b, rig, s, suffix):
    """Skin a continuous tube across the elbow. Let the cuff follow the wrist."""
    a, e, w = b.arm(s)
    top, trim, _ = b.colors
    r = b.arm_r
    long = b.style in ("hoodie", "jacket", "knit", "cardigan")
    start = len(m.group.objects)
    if long:
        tube(
            m,
            "Wrist rib",
            e,
            w,
            r,
            trim,
            [
                (0.80, 0.771),
                (0.824, 0.865),
                (0.943, 0.837),
                (0.99, 0.796),
                (1.02, 0.67),
            ],
        )
    else:
        arm(m, b, s, "Upper")
    for obj in list(m.group.objects)[start:]:
        attach(obj, rig, ("Forearm" if long else "Upper") + suffix)
    rows = (
        [
            (-1.29, 0.09),
            (-1.21, 0.69),
            (-1.075, 0.969),
            (-0.86, 1.035),
            (-0.53, 1.028),
            (-0.31, 0.996),
        ]
        if long
        else [(-0.22, 0.43), (-0.205, 0.72)]
    )
    rows += [
        (-0.16, 0.96),
        (-0.086, 0.978),
        (0, 1.012),
        (0.09, 1.03),
        (0.19, 1.016),
        (0.43, 1.078),
    ]
    rows += (
        [(0.63, 1.142), (0.71, 1.134), (0.79, 1.081), (0.845, 0.876), (0.859, 0.70)]
        if long
        else [(0.78, 0.88), (0.95, 0.777), (1.045, 0.70)]
    )
    verts = []
    faces = []
    n = 24
    for i, (t, radius) in enumerate(rows):
        center = e + (e - a) * t if t < 0 else e + (w - e) * t
        axis = (e - a).lerp(w - e, max(0, min(1, (t + 0.25) * 2))).normalized()
        x = Vector((0, 1, 0)).cross(axis).normalized()
        y = axis.cross(x)
        for j in range(n):
            theta = j * tau / n
            verts.append(
                center
                + (x * cos(theta) + y * sin(theta))
                * r
                * radius
                * (1 if long else 0.757)
            )
            if i:
                k = (i - 1) * n + j
                nxt = (i - 1) * n + (j + 1) % n
                faces.append((k, nxt, nxt + n, k + n))
    faces.extend([tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))])
    obj = m.mesh(
        "Flexible sleeve" if long else "Flexible arm",
        verts,
        faces,
        (0, 0, 0),
        top if long else b.look["skin"],
    )
    obj.parent = rig
    upper, lower = [
        obj.vertex_groups.new(name=p + suffix) for p in ("Upper", "Forearm")
    ]
    for i, (t, _) in enumerate(rows):
        weight = ease(t, -0.21, 0.21)
        ring = list(range(n * i, n * (i + 1)))
        upper.add(ring, 1 - weight, "REPLACE")
        lower.add(ring, weight, "REPLACE")
    mod = obj.modifiers.new("Elbow", "ARMATURE")
    mod.object = rig
    mod.use_deform_preserve_volume = True
    obj.modifiers.new("Fabric", "SUBSURF").render_levels = 2


def travel(b):
    # Distance per full stride, adapted to the ankle-to-hip length.
    return 1.03 * (b.waist - 0.056 - 0.068)


def gait(b, f, s):
    """World ankle position, held through 56% of each gait cycle."""
    t = (f - 1) / 24
    phase = (t + (0 if s == 1 else 0.5)) % 1
    swing = max(0, (phase - 0.56) / 0.44)
    forward = t - phase + 0.28 + ease(swing, 0, 1)
    lift = 0.047 * sin(pi * swing) ** 2
    return Vector((s * b.ankle, -travel(b) * forward, 0.068 + lift)), phase


def move_root(bone, f, offset):
    bone.location = bone.bone.matrix_local.to_3x3().transposed() @ offset
    bone.keyframe_insert("location", frame=f, group=bone.name)


def walk(b, bones, f):
    t = (f - 1) / 24
    wave = tau * (t - 0.03)
    stride = travel(b)
    offset = Vector(
        (
            0.014 * sin(wave),
            -stride * t,
            -0.028 * stride - 0.015 * (0.5 + 0.5 * cos(2 * wave)),
        )
    )
    move_root(bones["Root"], f, offset)
    rotate(bones["Spine"], f, x=3, y=2 * sin(wave), z=-5 * cos(wave))
    rotate(bones["Head"], f, x=-2 + sin(wave), y=-1.8 * sin(wave), z=3 * cos(wave))
    for s, suffix in SIDES.items():
        world, phase = gait(b, f, s)
        swing = max(0, (phase - 0.56) / 0.44)
        pitch = 0.30 * sin(pi * swing) ** 2 * cos(pi * swing)
        solve_limb(
            bones,
            suffix,
            world - offset,
            Vector((s * 0.06, -1, 0)),
            f,
            ("Leg", "Shin", "Foot"),
            Quaternion((1, 0, 0), pitch),
        )
        rotate(bones["Upper" + suffix], f, x=s * 24 * cos(wave - 0.17), y=s * 3)
        rotate(bones["Forearm" + suffix], f, x=-6 - 5 * sin(tau * phase))
        rotate(bones["Hand" + suffix], f, x=3, y=s * 5, z=s * 48)
        rotate(bones["Grip" + suffix], f, x=21 + 5 * sin(tau * phase))
        rotate(bones["Thumb" + suffix], f, x=13, y=-s * 8)


def sit_offset(b):
    """Hip travel from standing to sitting. `drop` lowers it onto a low stool."""
    angle = radians(85)
    fold = (b.waist - 0.056 - b.knee) * (1 - cos(angle)) + 0.005 * sin(angle)
    return Vector((0, 0, -fold - b.drop))


def cup_center(b, f):
    lift = ease(f, 65, 85) - ease(f, 91, 107)
    return sit_offset(b) + Vector(
        (0, -0.224 + 0.065 * lift, b.shoulder - 0.16 + 0.112 * lift)
    )


def seated(b, bones, f):
    # Fold about the actual hip and knee, retaining the stance of each shoe.
    offset = sit_offset(b)
    move_root(bones["Root"], f, offset)
    rotate(bones["Spine"], f)
    rotate(
        bones["Head"],
        f,
        x=9 - 6 * pulse(f, 64, 87, 109),
        z=3 * sin((f - SIT) * pi / 24),
    )
    for s, suffix in SIDES.items():
        rotate(bones["Leg" + suffix], f, x=-85)
        rotate(bones["Shin" + suffix], f, x=85)
        rotate(bones["Foot" + suffix], f)
        grip = cup_center(b, f) - offset + Vector((s * GRIP, 0.032, 0))
        hand = Quaternion((0, 1, 0), s * pi / 2) @ Quaternion((1, 0, 0), -pi / 2)
        solve_limb(
            bones,
            suffix,
            grip,
            Vector((s * 0.56, 0.15, -1)),
            f,
            ("Upper", "Forearm", "Hand"),
            hand,
        )
        rotate(bones["Grip" + suffix], f, x=32)
        rotate(bones["Thumb" + suffix], f, x=36, y=s * 6)


def choreograph(group, rig, b):
    fabric_and_hair(group, b)
    eyes = [o for o in group.objects if o.name.split(".")[0] in ("Eyes", "Light")]
    centers = [o.location.copy() for o in eyes]
    for f in [*range(1, STEPS + 2), *range(SIT, END + 1)]:
        if f < SIT:
            walk(b, rig.pose.bones, f)
        else:
            seated(b, rig.pose.bones, f)
        blink = max(pulse(f, t - 2, t, t + 2) for t in (19, 44, 78, 102))
        blink_eyes(eyes, centers, blink, f)
    rig.animation_data.action.name = rig.name + " • Walk / tea"
    # Poses are two independent takes, never tween the cut between them.
    for obj in [rig, *eyes]:
        for curve in obj.animation_data.action.fcurves:
            for point in curve.keyframe_points:
                point.interpolation = (
                    "CONSTANT" if point.co.x == STEPS + 1 else "LINEAR"
                )


def fabric_and_hair(group, b, *, walking=True):
    # Local variants preserve the original materials in the static library.
    variants = {}
    for obj in group.objects:
        mat = obj.active_material
        if mat is None:
            continue
        role = obj.name.split(".")[0]
        if walking and role == "Apron":
            apron_fold(obj, b)
        if role == "Eyes":
            key = "Iris"
        elif mat.name == "Clay " + b.look["hairColor"]:
            key = "Hair"
        elif role in ("Shirt", "Flexible sleeve", "Cuff", "Wrist rib", "Trousers"):
            key = "Fabric"
        else:
            continue
        if (mat, key) not in variants:
            variant = mat.copy()
            variant.name = key + " " + mat.name
            shader = variant.node_tree.nodes["Principled BSDF"]
            if key == "Hair":
                shader.inputs["Roughness"].default_value = 0.406
                shader.inputs["Coat Weight"].default_value = 0.138
            elif key == "Iris":
                shader.inputs["Roughness"].default_value = 0.24
                shader.inputs["Coat Weight"].default_value = 0.3
            else:
                shader.inputs["Sheen Weight"].default_value = 0.225
                if "Fine fibre" in variant.node_tree.nodes:
                    variant.node_tree.nodes["Fine fibre"].inputs[
                        "Scale"
                    ].default_value = 66
            variants[(mat, key)] = variant
        obj.active_material = variants[(mat, key)]


def apron_fold(obj, b):
    obj.shape_key_add(name="Standing")
    lap = obj.shape_key_add(name="Lap")
    sweep = obj.shape_key_add(name="Stride")
    for i, v in enumerate(obj.data.vertices):
        x, y, z = v.co
        t = max(0, b.waist - z - 0.003)
        lap.data[i].co = (x, y - t * 0.84, z + t * 0.997)
        sweep.data[i].co.y -= 0.67 * t
    for shape, first, last in [(lap, 0, 1), (sweep, 1, 0)]:
        shape.value = first
        shape.keyframe_insert("value", frame=STEPS + 1)
        shape.value = last
        shape.keyframe_insert("value", frame=SIT)
    for curve in obj.data.shape_keys.animation_data.action.fcurves:
        curve.keyframe_points[0].interpolation = "CONSTANT"
