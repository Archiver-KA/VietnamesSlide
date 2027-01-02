"""Compact clay meshes. Build in plant-relative coordinates, then calibrate once in metres."""

from collections import defaultdict
from math import cos, sin, tau
from random import Random

from mathutils import Vector
from shapes import Model

Z = Vector((0, 0, 1))
O = Vector((0, 0, 0))


def polar(a, d, z=0):
    return Vector((cos(a) * d, sin(a) * d, z))


def axes(axis):
    normal = axis.normalized()
    side = normal.orthogonal().normalized()
    return side, normal.cross(side)


class Plant:
    def __init__(self, seed, radius, density):
        self.r = Random(seed)
        self.radius = radius
        self.density = density
        self.data = defaultdict(lambda: ([], [], []))
        self.unit = self.r.uniform

    def patch(self, role, colour, verts, faces):
        points, polys, materials = self.data[role]
        n = len(points)
        points.extend(verts)
        for f in faces:
            polys.append(tuple(n + i for i in f))
            materials.append(colour)

    def tube(self, points, radii, colour, n=7, role="Stem"):
        lines = []
        for j, (pos, r) in enumerate(zip(points, radii, strict=True)):
            normal = (
                points[min(j + 1, len(points) - 1)] - points[max(j - 1, 0)]
            ).normalized()
            if j == 0:
                u, v = axes(normal)
            else:
                v = normal.cross(u).normalized()
                u = v.cross(normal)
            lines.extend(
                pos + (u * cos(i * tau / n) + v * sin(i * tau / n)) * r
                for i in range(n)
            )
        self.rings(role, colour, lines, n)

    def rings(self, role, c, verts, n):
        f = [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
        for j in range(0, len(verts) - n, n):
            for i in range(n):
                a = j + i
                b = j + (i + 1) % n
                f.append((a, b, b + n, a + n))
        self.patch(role, c, verts, f)

    def oval(self, p, w, h, c, role="Canopy", n=8):
        verts = []
        for z, t in [
            (-0.965, 0.26),
            (-0.59, 0.82),
            (0, 1),
            (0.59, 0.82),
            (0.965, 0.26),
        ]:
            verts.extend(p + polar(i * tau / n, w * t, z * h) for i in range(n))
        self.rings(role, c, verts, n)

    def leaf(self, p, ray, width, c, normal=Z, role="Leaves", heart=False):
        # A slightly folded blade with a raised centre vein and a turned tip.
        side = normal.cross(ray).normalized() * width
        mid = ray.normalized().cross(side)
        edge = p + ray * (0.26 if heart else 0.46)
        pts = [p, edge - side, edge + mid * 0.26, edge + side, p + ray - mid * 0.28]
        faces = [(0, 1, 2), (0, 2, 3), (1, 4, 2), (2, 4, 3)]
        if heart:
            pts.extend([p + side * 0.58 - ray * 0.18, p - side * 0.58 - ray * 0.18])
            faces.extend([(0, 3, 5), (0, 6, 1)])
        self.patch(role, c, pts, faces)

    def flower(self, p, r, c, count=5):
        axis = polar(self.unit(0, tau), 1, self.unit(0.18, 1.3)).normalized()
        u, v = axes(axis)
        for i in range(count):
            angle = i * tau / count
            d = u * cos(angle) + v * sin(angle)
            s = axis.cross(d) * r * 0.38
            edge = p + d * r * 0.78 + axis * r * 0.28
            self.patch(
                "Bloom",
                c,
                [
                    p,
                    edge - s,
                    p + d * r + axis * r * 0.21,
                    edge + s,
                    edge - axis * r * 0.18,
                ],
                [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)],
            )
        self.oval(
            p + axis * r * 0.22,
            r * 0.225,
            r * 0.215,
            "F8BB38" if c != "FFCE29" else "D6761D",
            "Bloom",
            5,
        )

    def publish(self, g, height):
        points = [p for vertices, _, _ in self.data.values() for p in vertices]
        low = min(p.z for p in points)
        scale = height / (max(p.z for p in points) - low)
        m = Model(g)
        for part, (verts, faces, colors) in self.data.items():
            o = m.mesh(
                part,
                [((p.x * scale), (p.y * scale), (p.z - low) * scale) for p in verts],
                faces,
                O,
                None,
            )
            palette = dict.fromkeys(colors)
            for i, c in enumerate(palette):
                palette[c] = i
                m.finish(o, c)
            o.data.polygons.foreach_set("material_index", [palette[c] for c in colors])
        return [
            [
                round(func((p[j] - (low if j == 2 else 0)) * scale for p in points), 5)
                for j in range(3)
            ]
            for func in (min, max)
        ]
