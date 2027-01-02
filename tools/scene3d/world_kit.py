"""Link Easy Viet World assets and raise venues from flat placement rows.

A reference looks like `house.upper_4`. Libraries stay linked with relative
paths, so the folders under assets/reference move together.
"""

from math import radians

import bpy
from contract import SOURCE, number, read, require
from kit import WORLD
from mathutils import Matrix, Vector
from studio import link, rgb

REFERENCE = SOURCE.parent / "reference"
FAMILIES = {
    "street": ("street-v1", "street-library.blend"),
    "flora": ("flora-v1", "flora-library.blend"),
    "sidewalk": ("sidewalk-v1", "sidewalk-library.blend"),
    "vehicle": ("vehicle-v1", "vehicle-library.blend"),
    "house": ("house-v1", "house-library.blend"),
}
LAYERS = ("shell", "inside", "front")


def venues():
    return read(WORLD / "architecture/venues.json")


def inventories():
    return {
        f: read(REFERENCE / folder / "inventory.json")
        for f, (folder, _) in FAMILIES.items()
    }


def record(catalogs, ref):
    family, _, key = ref.partition(".")
    require(family in catalogs and key in catalogs[family], "unknown asset: " + ref)
    return catalogs[family][key]


def parse(row):
    """[reference, x, y, z, yaw degrees, paint]. The last two are optional."""
    require(4 <= len(row) <= 6 and all(map(number, row[1:4])), str(row))
    yaw = row[4] if len(row) > 4 else 0
    paint = row[5] if len(row) > 5 else None
    require(number(yaw) and (paint is None or len(paint) == 6), str(row))
    return row[0], Vector(row[1:4]), yaw, paint


class World:
    def __init__(self, scene):
        self.scene = scene
        self.catalogs = inventories()
        self.groups = {}
        self.records = []

    def load(self, refs):
        """Open every library once, then link the requested collections."""
        wanted = {}
        for ref in sorted(set(refs) - self.groups.keys()):
            wanted.setdefault(ref.partition(".")[0], []).append(ref)
        for family, keys in wanted.items():
            folder, blend = FAMILIES[family]
            names = [record(self.catalogs, ref)["collection"] for ref in keys]
            path = str(REFERENCE / folder / blend)
            with bpy.data.libraries.load(path, link=True) as (_, out):
                out.collections = names
            for ref, group in zip(keys, out.collections):
                require(group is not None, "missing collection: " + ref)
                self.groups[ref] = group

    def put(self, parent, ref, at, yaw=0, paint=None, *, scale=1, name=None):
        if ref not in self.groups:
            self.load([ref])
        o = link(parent, name or ref, None, (0, 0, 0))
        o.instance_type = "COLLECTION"
        o.instance_collection = self.groups[ref]
        o.matrix_world = (
            Matrix.Translation(at)
            @ Matrix.Rotation(radians(yaw), 4, "Z")
            @ Matrix.Scale(scale, 4)
        )
        o.empty_display_size = 0.12
        if paint:
            # Read by the painted materials through the instancer attribute.
            o["paint"] = list(rgb("#" + paint))
        self.records.append(
            {
                "asset": ref,
                "object": o.name,
                "at": [round(v, 4) for v in at],
                "yaw": yaw,
                **({"paint": paint} if paint else {}),
            }
        )
        return o

    def erect(self, name, spec, at=(0, 0, 0), layers=LAYERS, paint=None):
        """Place every module at scene level. Nested instances would lose paint."""
        self.load([row[0] for layer in layers for row in spec[layer]])
        result = {}
        for layer in layers:
            group = bpy.data.collections.new(f"Venue.{name}.{layer}")
            self.scene.collection.children.link(group)
            for row in spec[layer]:
                ref, offset, yaw, own = parse(row)
                self.put(
                    group,
                    ref,
                    Vector(at) + offset,
                    yaw,
                    own,
                    name=f"{name}.{ref}",
                )
            result[layer] = group
        return result
