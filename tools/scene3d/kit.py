"""Shared clay modelling kit and publisher for the Easy Viet World libraries.

Sources in assets/source/world-v1 own identity, sizes and learning hints.
Python owns geometry. Every family publishes an inventory in metres, a native
Blender asset library and one contact sheet.
"""

from contextlib import contextmanager
from math import cos, pi, sin, tau
from pathlib import Path

import bpy
from contract import SOURCE, read, require
from ensemble import setup
from mathutils import Matrix
from room_library import bounds, write_json
from shapes import Model
from street_catalog import catalogue
from street_parts import text
from studio import link, rgb

WORLD = SOURCE / "world-v1"
ROOT = SOURCE.parents[1]

INK = "2D414C"
TEAL = "136361"
JADE = "2F8F7B"
BRASS = "E99C43"
MILK = "FFF4CC"
RED = "DC4836"
BLUE = "3C7FB8"
METAL = "75878C"
STEEL = "C4D2D3"
PALE = "D5DEDC"
WOOD = "B9713F"
OAK = "D99A65"
DARK = "7A4A2F"
PAINT = "@"


def clay(name, color, roughness=0.58, specular=0.32):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    mat.diffuse_color = (*rgb("#" + color), 1)
    shader = mat.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = mat.diffuse_color
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Specular IOR Level"].default_value = specular
    return mat, shader


def painted(color):
    """A surface whose colour can be replaced by the instance's `paint` property."""
    name = "Paint " + color
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat, shader = clay(name, color)
    tree = mat.node_tree
    attr = tree.nodes.new("ShaderNodeAttribute")
    attr.attribute_type = "INSTANCER"
    attr.attribute_name = "paint"
    mix = tree.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = (*rgb("#" + color), 1)
    tree.links.new(attr.outputs["Alpha"], mix.inputs["Factor"])
    tree.links.new(attr.outputs["Color"], mix.inputs["B"])
    tree.links.new(mix.outputs["Result"], shader.inputs["Base Color"])
    return mat


def glass(name="Glass", color="E9F7F4", opacity=0.07):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat, shader = clay(name, color, 0.22, 0.45)
    shader.inputs["Alpha"].default_value = opacity
    return mat


class Kit(Model):
    def finish(self, obj, color):
        if not color:
            return obj
        if color.startswith(PAINT):
            obj.data.materials.append(painted(color[1:]))
        elif color == "glass":
            obj.data.materials.append(glass())
        elif color == "tint":
            obj.data.materials.append(glass("Window tint", "8FC0CF", 0.72))
        else:
            return super().finish(obj, color)
        return obj

    @contextmanager
    def sub(self, at=(0, 0, 0), yaw=0, scale=1, pitch=0, roll=0):
        """Place everything modelled inside the block as one rigid group."""
        before = set(self.group.objects)
        yield self
        bpy.context.view_layer.update()
        move = (
            Matrix.Translation(at)
            @ Matrix.Rotation(yaw, 4, "Z")
            @ Matrix.Rotation(pitch, 4, "X")
            @ Matrix.Rotation(roll, 4, "Y")
            @ Matrix.Scale(scale, 4)
        )
        for o in set(self.group.objects) - before:
            if o.parent is None:
                o.matrix_basis = move @ o.matrix_basis

    def taper(self, name, a, b, sa, sb, color, bevel=0.008):
        """A square limb between two centres, for splayed legs and posts."""
        verts = []
        for (x, y, z), (w, d) in ((b, sb), (a, sa)):
            verts += [
                (x + i * w / 2, y + j * d / 2, z)
                for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))
            ]
        faces = [(3, 2, 1, 0), (4, 5, 6, 7)] + [
            (i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)
        ]
        o = self.mesh(name, verts, faces, (0, 0, 0), color, False)
        mod = o.modifiers.new("Radius", "BEVEL")
        mod.width, mod.segments = bevel, 3
        o.modifiers.new("Normals", "WEIGHTED_NORMAL")
        return o

    def prism(self, name, outline, width, color, bevel=0.02, x=0, smooth=3):
        """Extrude a side profile [(y, z)] across X. Used for vehicle bodies."""
        n = len(outline)
        area = sum(
            outline[i][0] * outline[(i + 1) % n][1]
            - outline[(i + 1) % n][0] * outline[i][1]
            for i in range(n)
        )
        if area < 0:
            outline = outline[::-1]
        verts = [(s * width / 2, y, z) for s in (-1, 1) for y, z in outline]
        faces = [tuple(reversed(range(n))), tuple(range(n, 2 * n))] + [
            (i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)
        ]
        o = self.mesh(name, verts, faces, (x, 0, 0), color, False)
        mod = o.modifiers.new("Radius", "BEVEL")
        mod.width, mod.segments, mod.limit_method = bevel, smooth, "ANGLE"
        mod.angle_limit = 0.3
        o.modifiers.new("Normals", "WEIGHTED_NORMAL")
        return o

    def hoop(self, name, at, r, t, color, axis="Z"):
        """A ring around any axis with its origin at the centre."""
        o = self.ring(name, (0, 0, 0), r, t, color)
        o.location = at
        if axis == "X":
            o.rotation_euler.y = pi / 2
        elif axis == "Y":
            o.rotation_euler.x = pi / 2
        return o

    def label(self, value, at, size, color=MILK):
        text(self, value, at, size, color)

    def anchor(self, name, at, yaw=0):
        """A metric mounting point. Empties are invisible in renders."""
        o = link(self.group, "Anchor." + name, None, at)
        o.empty_display_type = "ARROWS"
        o.empty_display_size = 0.08
        o.rotation_euler.z = yaw
        return o

    def wheel(self, name, at, r, w, *, spokes=0, hub=METAL, tyre=INK, rim=PALE):
        """Axle along X. The origin sits at the axle so the part can spin."""
        h = w / 2
        root = self.lathe(
            name,
            at,
            [
                (-h * 0.55, r * 0.74),
                (-h, r * 0.82),
                (-h * 0.86, r * 0.94),
                (-h * 0.4, r),
                (h * 0.4, r),
                (h * 0.86, r * 0.94),
                (h, r * 0.82),
                (h * 0.55, r * 0.74),
            ]
            if not spokes
            else [
                (-h * 0.3, r * 0.84),
                (-h, r * 0.9),
                (-h * 0.5, r * 0.985),
                (0, r),
                (h * 0.5, r * 0.985),
                (h, r * 0.9),
                (h * 0.3, r * 0.84),
                (-h * 0.3, r * 0.84),
            ],
            tyre,
            36,
        )
        if spokes:
            # Open the tyre: drop both end caps left by the lathe.
            mesh = root.data
            keep = [tuple(p.vertices) for p in mesh.polygons if len(p.vertices) == 4]
            verts = [tuple(v.co) for v in mesh.vertices]
            mats = list(mesh.materials)
            mesh.clear_geometry()
            mesh.from_pydata(verts, [], keep)
            mesh.materials.clear()
            for mat in mats:
                mesh.materials.append(mat)
            for p in mesh.polygons:
                p.use_smooth = True
        root.rotation_euler.y = pi / 2
        parts = []
        if spokes:
            parts.append(self.ring("Rim", (0, 0, 0), r * 0.84, r * 0.035, rim))
            for i in range(spokes):
                a = tau * i / spokes
                parts.append(
                    self.rod(
                        "Spoke",
                        (0, 0, 0),
                        (r * 0.83 * cos(a), r * 0.83 * sin(a), 0),
                        max(0.003, r * 0.016),
                        rim,
                    )
                )
            parts.append(self.cyl("Hub", (0, 0, 0), r * 0.11, w * 1.5, hub))
        else:
            parts.append(self.cyl("Rim", (0, 0, 0), r * 0.68, w * 0.84, rim, 0.01))
            parts.append(self.cyl("Hub", (0, 0, 0), r * 0.24, w * 1.02, hub, 0.006))
        for p in parts:
            p.parent = root
        return root


def sources(*files):
    """Merge the ordered source records of a family and reject duplicate IDs."""
    result = {}
    for name in files:
        for key, spec in read(WORLD / name).items():
            require(key not in result, "duplicate asset: " + key)
            require(
                spec["name"]
                and spec["group"]
                and isinstance(spec["components"], list)
                and isinstance(spec["interactions"], list),
                key,
            )
            result[key] = spec
    return result


def measure(group, deps):
    points = []
    for o in group.objects:
        if o.type not in ("MESH", "CURVE"):
            continue
        ev = o.evaluated_get(deps)
        mesh = ev.to_mesh()
        points.extend(ev.matrix_world @ v.co for v in mesh.vertices)
        ev.to_mesh_clear()
    return bounds(points)


def publish(
    folder, family, title, specs, make, *, columns=8, tile=250, pitch=26, sheet=True
):
    """Build native collections, then derive every measurement from them."""
    prefix = f"EV.{family.capitalize()}."
    folder.mkdir(parents=True, exist_ok=True)
    scene = setup()
    scene.view_settings.exposure = -0.3
    require(set(specs) == set(make), str(set(specs) ^ set(make)))
    groups = {}
    for key, spec in specs.items():
        g = bpy.data.collections.new(prefix + key)
        scene.collection.children.link(g)
        make[key](Kit(g), spec)
        g.asset_mark()
        g.asset_data.description = spec["name"]
        for tag in ("Easy Viet", spec["group"]):
            g.asset_data.tags.new(tag)
        g["key"] = key
        groups[key] = g
    bpy.context.view_layer.update()
    deps = bpy.context.evaluated_depsgraph_get()
    inventory = {}
    for key, g in groups.items():
        box = measure(g, deps)
        anchors = {
            o.name.split(".")[1]: [round(v, 5) for v in o.matrix_world.translation]
            for o in g.objects
            if o.name.startswith("Anchor.")
        }
        spec = specs[key]
        inventory[key] = {
            "name": spec["name"],
            "group": spec["group"],
            "collection": g.name,
            "mount": spec.get("mount", "floor"),
            "bounds": box,
            "components": spec["components"],
            "interactions": spec["interactions"],
            **({"anchors": anchors} if anchors else {}),
        }
    write_json(folder / "inventory.json", inventory)
    library = family + "-library"
    if sheet:
        catalogue(
            folder,
            scene,
            groups,
            inventory,
            columns=columns,
            title=title,
            library=library,
            pitch=pitch,
            tile=tile,
        )
    else:
        bpy.data.libraries.write(
            str(folder / (library + ".blend")),
            set(groups.values()),
            compress=True,
            fake_user=True,
        )
    return inventory


def cli(doc):
    import argparse

    parser = argparse.ArgumentParser(description=doc)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--draft", action="store_true", help="skip the contact sheet")
    args = parser.parse_args()
    return args.folder.resolve(), args
