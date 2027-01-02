"""Soft clay plant meshes. Build in plant-relative units, then calibrate once in metres.

Every primitive is closed, rounded and smooth shaded so foliage reads like the
café tree and the eleven characters. There are no single-sided or pointed blades.
"""

from collections import defaultdict
from math import cos, pi, sin, tau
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

    def rings(self, role, c, verts, n):
        f = [tuple(reversed(range(n))), tuple(range(len(verts) - n, len(verts)))]
        for j in range(0, len(verts) - n, n):
            for i in range(n):
                a = j + i
                b = j + (i + 1) % n
                f.append((a, b, b + n, a + n))
        self.patch(role, c, verts, f)

    def tube(self, points, radii, colour, n=10, role="Stem"):
        """A limb with domed ends. Control points are smoothed once."""
        pts, rad = [points[0]], [radii[0]]
        for j in range(len(points) - 1):
            a, b = points[j], points[j + 1]
            before = points[max(j - 1, 0)]
            after = points[min(j + 2, len(points) - 1)]
            pts.append((a + b) * 0.5625 - (before + after) * 0.0625)
            rad.append((radii[j] + radii[j + 1]) / 2)
            pts.append(b)
            rad.append(radii[j + 1])
        first = (pts[0] - pts[1]).normalized() * rad[0]
        last = (pts[-1] - pts[-2]).normalized() * rad[-1]
        pts = [pts[0] + first * 0.55] + pts + [pts[-1] + last * 0.55]
        rad = [rad[0] * 0.6] + rad + [rad[-1] * 0.6]
        lines = []
        for j, (pos, r) in enumerate(zip(pts, rad, strict=True)):
            normal = (pts[min(j + 1, len(pts) - 1)] - pts[max(j - 1, 0)]).normalized()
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

    def oval(self, p, w, h, c, role="Canopy", n=16, axis=Z):
        """A smooth ball, flattened or stretched along its axis."""
        u, v = (Vector((1, 0, 0)), Vector((0, 1, 0))) if axis is Z else axes(axis)
        rows = max(5, n // 2 + 1)
        verts = []
        for j in range(rows):
            t = (j / (rows - 1) - 0.5) * 0.93 * pi
            verts.extend(
                p
                + (u * cos(i * tau / n) + v * sin(i * tau / n)) * (w * cos(t))
                + axis.normalized() * (h * sin(t) / sin(0.465 * pi))
                for i in range(n)
            )
        self.rings(role, c, verts, n)

    def pad(
        self,
        p,
        ray,
        width,
        c,
        *,
        normal=Z,
        bend=0.18,
        thick=0.3,
        tip=0.5,
        role="Leaves",
        n=10,
        rows=7,
    ):
        """A thick paddle leaf. `tip` places the widest point along the blade."""
        length = ray.length
        d = ray.normalized()
        side = normal.cross(d)
        side = (side if side.length > 1e-3 else d.orthogonal()).normalized()
        up = d.cross(side)
        verts = []
        for j in range(rows):
            t = 0.012 + 0.976 * j / (rows - 1)
            # Blend two quarter ellipses at the widest point for a blunt end.
            s = t / tip if t < tip else (1 - t) / (1 - tip)
            w = width * max(0.1, (1 - (1 - s) ** 2) ** 0.5)
            centre = p + d * (length * t) - up * (bend * length * t * t)
            for i in range(n):
                a = i * tau / n
                # Dish the upper face so the centre vein catches the light.
                x, y = cos(a), sin(a)
                lift = y * thick * (1 - 0.35 * (1 - abs(x)) * (y > 0)) + 0.16 * x * x
                verts.append(centre + side * (x * w) + up * (lift * w))
        self.rings(role, c, verts, n)

    def heart(self, p, ray, width, c, vein):
        """A cushioned heart with two round shoulders beside the stem."""
        length = ray.length
        d = ray.normalized()
        side = Z.cross(d).normalized()
        up = d.cross(side)
        n = 28
        verts = []
        for scale, lift in (
            (0.55, -0.11),
            (0.9, -0.09),
            (1, 0),
            (0.9, 0.09),
            (0.5, 0.14),
        ):
            for i in range(n):
                a = i * tau / n
                x = 16 * sin(a) ** 3 / 16
                y = (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a)) / 17
                along = 0.36 - 0.56 * y
                droop = 0.2 * along * abs(along) + 0.14 * x * x
                verts.append(
                    p
                    + d * (length * (0.36 + (along - 0.36) * scale))
                    + side * (width * x * scale)
                    + up * (width * lift - length * droop * scale)
                )
        self.rings("Leaves", c, verts, n)
        self.tube(
            [
                p + up * width * 0.1,
                p + d * length * 0.36 + up * (width * 0.13 - length * 0.03),
                p + d * length * 0.8 + up * (width * 0.06 - length * 0.15),
            ],
            [width * 0.06, width * 0.05, width * 0.02],
            vein,
            6,
            "Veins",
        )

    def flower(self, p, r, c, count=5, axis=None, heart="FFC247"):
        """Round petals around a button centre."""
        axis = (axis or polar(self.unit(0, tau), 1, self.unit(0.4, 1.4))).normalized()
        u, v = axes(axis)
        turn = self.unit(0, tau)
        for i in range(count):
            angle = turn + i * tau / count
            d = u * cos(angle) + v * sin(angle)
            self.pad(
                p + d * r * 0.08,
                d * r * 0.95 + axis * r * 0.3,
                r * (0.43 if count > 3 else 0.56),
                c,
                normal=axis,
                bend=0.05,
                thick=0.38,
                tip=0.6,
                role="Bloom",
                n=8,
                rows=5,
            )
        self.oval(p + axis * r * 0.2, r * 0.27, r * 0.22, heart, "Bloom", 8, axis)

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
