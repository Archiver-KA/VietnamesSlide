"""Metric characters built on the shared café hierarchy."""

import re
from math import acos, degrees, radians

import bpy
from contract import SOURCE, STUDIO, number, read, require, validate_people
from faces import sculpt
from footwear import sneaker
from gestures import blink_eyes, pulse, rotate, wave_cycle
from mathutils import Euler, Vector
from rig import SIDES, attach, skeleton
from shapes import Model
from tailoring import hem, trousers
from wardrobe import arm, shirt

LOOKS = SOURCE / "cast-v1" / "looks.json"
PEOPLE = STUDIO / "people.json"
STYLES = {
    "knit",
    "bakery",
    "polo",
    "hoodie",
    "overalls",
    "cardigan",
    "stripe",
    "jacket",
}


def catalog(override=None):
    people = read(PEOPLE)
    validate_people(people)
    spec = read(LOOKS)
    looks = spec["people"]
    outfits = spec["outfits"]
    require(
        spec["version"] == 1 and set(looks) == {p["id"] for p in people},
        "cast mismatch",
    )

    def color(x):
        return re.fullmatch("[0-9A-F]{6}", x)

    for outfit in outfits.values():
        require(
            outfit["style"] in STYLES
            and all(color(outfit[k]) for k in ("top", "trim", "leg", "shoe")),
            "unknown outfit or color",
        )
    require(override is None or override in outfits, "unknown preset")
    cast = {}
    for p in sorted(people, key=lambda p: (p["age"], p["heightCm"])):
        key = p["id"]
        look = looks[key]
        require(
            re.fullmatch("[a-z][a-z0-9_]*", key)
            and look["gender"] in ("female", "male"),
            "invalid identity",
        )
        require(
            isinstance(look.get("glasses", False), bool)
            and color(look["skin"])
            and color(look["hairColor"])
            and look["outfit"] in outfits,
            "invalid palette",
        )
        require(number(look["build"]) and 0.85 <= look["build"] <= 1.15, "build")
        outfit = override or look["outfit"]
        cast[key] = Body(p, {**look, "outfit": outfit}, outfits[outfit])
    return cast


class Body:
    def __init__(self, p, look, cloth):
        self.person = p
        self.look = look
        self.cloth = cloth
        self.style = cloth["style"]
        self.colors = tuple(cloth[k] for k in ("top", "trim", "leg"))
        self.young = p["age"] < 12
        self.hair = look.get("hairStyle", p["hair"])
        require(
            self.hair
            in {
                "high-bun",
                "bun",
                "low-bun",
                "pony",
                "twins",
                "parted",
                "pixie",
                "tousled",
                "swept",
            },
            "unknown hairstyle",
        )
        self.height = p["heightCm"] / 100
        front = p["front"]
        q = p["threeQuarter"]
        h = front["sole"] - front["top"]
        d = front["chin"] - front["top"]
        self.r = ((0.15 if self.young else 0.138) + 0.685 * d / h) / 2
        self.rx = self.r * (0.968 + 0.603 * (front["cheekWidth"] / d - 0.594))
        self.eye_z = 1 - 2 * (front["eyes"] - front["top"]) / d
        self.eye_x = front["eyeSpacing"] / front["cheekWidth"] * 0.762
        projected = (q["eyeSpacing"] / (q["chin"] - q["top"])) / (
            front["eyeSpacing"] / d
        )
        require(0 < projected <= 1, "invalid eye projection")
        self.yaw = degrees(acos(projected))
        self.shoulder = (
            1 - 2 * self.r - 0.051 - 0.18 * (front["shoulders"] - front["chin"]) / h
        )
        self.waist = (front["sole"] - front["hips"]) / h * 0.359 + 0.310
        self.rise = 0.096 if self.young else 0.106
        self.crotch = self.waist - self.rise
        self.rolled = self.style in ("hoodie", "jacket", "overalls")
        self.cuff = 0.128 if self.rolled else 0.107
        self.knee = 0.55 * (front["sole"] - front["knee"]) / h + 0.25 * self.crotch
        self.width = (0.059 + 0.271 * front["shoulderWidth"] / h) * look["build"]
        self.arm_r = self.width * (0.495 if self.style in ("knit", "hoodie") else 0.407)
        self.hip = self.width * 0.528
        self.ankle = self.hip + 0.013
        self.drop = 0.0
        require(
            self.cuff + 0.04
            < self.knee
            < self.crotch - 0.04
            < self.waist
            < self.shoulder
            < 1 - 2 * self.r,
            "inverted landmarks",
        )

    def arm(self, side):
        length = (self.shoulder - self.waist) * 0.39 + 0.062
        a = Vector((side * self.width * 0.985, 0, self.shoulder - 0.018))
        e = a + Vector((side * 0.055, -0.022, -length))
        w = e + Vector((-side * 0.011, -0.035, -length * 0.93))
        return a, e, w

    def layout(self, bone, articulated=False):
        bone("Root", (0, 0, 0), (0, 0, 0.115))
        bone("Spine", (0, 0, self.waist - 0.04), (0, 0, self.shoulder + 0.022), "Root")
        bone("Head", (0, 0, 1 - 2 * self.r), (0, 0, 1 - self.r), "Spine")
        for s, suffix in SIDES.items():
            a, e, w = self.arm(s)
            bone("Upper" + suffix, a, e, "Spine")
            bone("Forearm" + suffix, e, w, "Upper" + suffix)
            bone("Hand" + suffix, w, w + Vector((0, 0, -0.06)), "Forearm" + suffix)
            x = self.hip * s
            hip = (x, 0, self.waist - 0.056)
            ankle = (s * self.ankle, 0, 0.068)
            if articulated:
                knee = (s * (self.hip + 0.006), -0.005, self.knee)
                bone("Leg" + suffix, hip, knee, "Root")
                bone("Shin" + suffix, knee, ankle, "Leg" + suffix)
                bone(
                    "Grip" + suffix,
                    w + Vector((0, -0.009, -0.038)),
                    w + Vector((0, -0.009, -0.071)),
                    "Hand" + suffix,
                )
                bone(
                    "Thumb" + suffix,
                    w + Vector((-s * 0.017, -0.018, -0.012)),
                    w + Vector((-s * 0.031, -0.018, -0.042)),
                    "Hand" + suffix,
                )
            else:
                bone("Leg" + suffix, hip, ankle, "Root")
            bone(
                "Foot" + suffix,
                ankle,
                (s * (self.ankle + 0.011), -0.089, 0.038),
                ("Shin" if articulated else "Leg") + suffix,
            )


def animate(group, rig):
    bones = rig.pose.bones
    eyes = [o for o in group.objects if o.name.split(".")[0] in ("Eyes", "Light")]
    centers = [o.location.copy() for o in eyes]
    for f in range(1, 73):
        lift, sway = wave_cycle(f - 4)
        nod = pulse(f, 43, 50, 59)
        rotate(bones["Head"], f, x=10 * nod - 4 * lift, y=-5 * lift, z=-4 * lift)
        blink = max(pulse(f, t - 2, t, t + 3) for t in (24, 50))
        blink_eyes(eyes, centers, blink, f)
        for s, suffix in SIDES.items():
            amount = lift if s == -1 else 0
            check = pulse(f, 60, 72, 84)
            turn = Euler(
                tuple(map(radians, (-21 * amount, s * (-48 * amount - 74 * check), 0)))
            ).to_quaternion()
            swing = Euler(
                tuple(
                    map(
                        radians,
                        (
                            -155 * amount,
                            s * ((10 + 17 * sway) * amount - 88 * check),
                            0,
                        ),
                    )
                )
            ).to_quaternion()
            fingers = Euler(
                tuple(
                    map(
                        radians,
                        (-171 * amount, s * ((7 + 29 * sway) * amount - 90 * check), 0),
                    )
                )
            ).to_quaternion()
            for part, delta in [
                ("Upper", turn),
                ("Forearm", turn.inverted() @ swing),
                ("Hand", swing.inverted() @ fingers),
            ]:
                pose = bones[part + suffix]
                basis = pose.bone.matrix_local.to_quaternion()
                q = basis.inverted() @ delta @ basis
                q.make_compatible(pose.rotation_quaternion)
                pose.rotation_quaternion = q
                pose.keyframe_insert("rotation_quaternion", frame=f, group=pose.name)
    rig.animation_data.action.name = rig.name + " • wave / nod / T"


def build_person(scene, b, *, articulated=False, performance=None):
    if performance:
        from closeup import hand

        articulated = True
    p = b.person
    group = bpy.data.collections.new("EV." + p["id"])
    scene.collection.children.link(group)
    bpy.context.view_layer.update()
    rig = skeleton(group, "Rig." + p["id"], lambda bone: b.layout(bone, articulated))
    m = Model(group)

    def part(bone, fn, *args):
        start = len(group.objects)
        fn(m, b, *args)
        for obj in list(group.objects)[start:]:
            parent = bone
            if articulated and bone.startswith("Hand"):
                part_name = obj.name.split(".")[0]
                if part_name in ("Finger", "Fingertip"):
                    parent = "Grip" + bone[-2:]
                elif part_name == "Thumb":
                    parent = "Thumb" + bone[-2:]
            attach(obj, rig, parent)

    part("Head", sculpt, bool(performance))
    part("Spine", shirt)
    trousers(m, b, rig)
    for s, suffix in SIDES.items():
        part(("Shin" if articulated else "Leg") + suffix, hem, s)
        part("Foot" + suffix, sneaker, s)
        if articulated:
            from articulation import sleeve

            sleeve(m, b, rig, s, suffix)
        for section in ("Hand",) if articulated else ("Upper", "Forearm", "Hand"):
            part(section + suffix, hand if performance else arm, s, section)
    for color in b.colors:
        mat = bpy.data.materials.get("Clay " + color)
        if mat and not mat.node_tree.nodes.get("Fine fibre"):
            shader = mat.node_tree.nodes["Principled BSDF"]
            shader.inputs["Roughness"].default_value = 0.78
            shader.inputs["Sheen Weight"].default_value = 0.13
            nodes = mat.node_tree.nodes
            noise = nodes.new("ShaderNodeTexNoise")
            noise.name = "Fine fibre"
            noise.location = (-760, -310)
            noise.inputs["Scale"].default_value = 104
            noise.inputs["Detail"].default_value = 1
            bump = nodes.new("ShaderNodeBump")
            bump.location = (-470, -310)
            bump.inputs["Strength"].default_value = 0.22
            bump.inputs["Distance"].default_value = 0.00068
            mat.node_tree.links.new(noise.outputs["Fac"], bump.inputs["Height"])
            mat.node_tree.links.new(bump.outputs["Normal"], shader.inputs["Normal"])
    if performance:
        performance(group, rig, b)
    elif articulated:
        from articulation import choreograph

        choreograph(group, rig, b)
    else:
        animate(group, rig)
    rig.scale = (b.height,) * 3
    for prop, value in {
        "id": p["id"],
        "age": p["age"],
        "heightCm": p["heightCm"],
        "gender": b.look["gender"],
        "outfit": b.look["outfit"],
        "hair": b.hair,
    }.items():
        group[prop] = value
    scene.collection.children.unlink(group)
    group.asset_mark()
    group.asset_data.description = (
        p["name"] + " • " + str(p["age"]) + " • " + b.look["outfit"]
    )
    return group
