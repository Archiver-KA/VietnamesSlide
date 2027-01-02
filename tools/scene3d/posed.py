"""Single-frame character poses for film stills. Targets scale with each arm.

Standing and seated people share the calibrated rig, wrist sockets and fabric
solver of phases 9 and 16. A low chair lowers the hips to its real seat plane;
a high chair keeps the natural thigh angle and reports the free foot height.
"""

from dataclasses import dataclass, field
from math import pi

import bpy
from articulation import apron_fold, sit_offset
from closeup import role
from contract import require
from interaction_study import perform
from interactions import Grip, Pose, desk, down, rx, rz, tea
from mathutils import Matrix, Vector
from mathutils import Quaternion as Q
from people import build_person, catalog
from rig import SIDES
from seated_batch import pose_legs
from visit import fit_tea_sleeves

V = Vector
TOLERANCE = 0.002
# The deepest hip drop keeps the knees below the chest on the lowest stool.
DROP = 0.085
# Beat of the interaction take where the smile peaks. One key holds for every frame.
SMILE = 28


def ry(a):
    return Q((0, 1, 0), a)


def arm(b, s, x, y, z):
    """A wrist target in arm lengths from the shoulder. x points outward."""
    shoulder, elbow, wrist = b.arm(s)
    length = (elbow - shoulder).length + (wrist - elbow).length
    return shoulder + V((s * x, y, z)) * length


def hang(b, s):
    return Grip(arm(b, s, 0.3, -0.1, -0.9), rz(s * 1.1), 0.42, 32, 0.3)


def raised(b, s):
    return Grip(arm(b, s, 0.5, -0.38, 0.22), ry(s * 0.2) @ rx(-pi + 0.1), 0.02, 8, 0.02)


def open_palm(b, s, side=0.42, lift=-0.36):
    turn = rz(s * 0.35) @ ry(-s * 2.5) @ down(0.1)
    return Grip(arm(b, s, side, -0.55, lift), turn, 0.12, 18, 0.06)


def pointing(b, s):
    return Grip(arm(b, s, 0.78, -0.42, -0.02), rz(s * 1.02) @ down(0), 1.1, 62, 0)


def carry(b, s, height=-0.5, width=0.05, depth=-0.52):
    return Grip(
        arm(b, s, -width, depth, height),
        rz(-s * 0.5) @ ry(s * pi / 2) @ down(0.1),
        0.35,
        30,
        0.35,
    )


def lap(b, s):
    return Grip(arm(b, s, 0.02, -0.56, -0.66), rz(-s * 0.25) @ down(0.5), 0.35, 30, 0.3)


def hold_up(b, s):
    """One hand around a small upright object at chest height."""
    return Grip(
        arm(b, s, 0.05, -0.62, -0.28), ry(s * pi / 2) @ down(-0.1), 0.95, 70, 0.95
    )


def pouring(b, s):
    """Lift a kettle by its handle above a counter-top brewer."""
    return Grip(
        arm(b, s, 0.12, -0.6, 0.02), ry(s * pi / 2) @ down(-0.1), 0.95, 70, 0.95
    )


def lean(b, s):
    """Hands resting on a counter or a handlebar in front."""
    return Grip(arm(b, s, 0.1, -0.66, -0.55), down(0.25), 0.55, 40, 0.5)


# name: (right hand, left hand, look, head turn). Right is the character's right.
POSES = {
    "stand": (hang, hang, 0.25, 0),
    "wave": (raised, hang, 0.1, -3),
    "wave_left": (hang, raised, 0.1, 3),
    "talk": (open_palm, hang, 0.2, 3),
    "talk_left": (hang, open_palm, 0.2, -3),
    "welcome": (open_palm, open_palm, 0.2, 0),
    "point": (pointing, hang, 0.1, -16),
    "point_left": (hang, pointing, 0.1, 16),
    "hold": (hold_up, hang, 0.35, 0),
    "offer": (hold_up, open_palm, 0.35, 0),
    "carry": (carry, carry, 0.45, 0),
    "counter": (lean, lean, 0.45, 0),
    "serve": (hold_up, lean, 0.45, 0),
    "pour": (pouring, lean, 0.7, -4),
    "lap": (lap, lap, 0.2, 0),
    "lap_talk": (open_palm, lap, 0.2, 2),
    "lap_wave": (raised, lap, 0.1, 0),
    "lap_hold": (hold_up, lap, 0.3, 0),
}


@dataclass
class Chair:
    """Only the parts of a seat that the leg solver reads."""

    chair: tuple


@dataclass
class Posed:
    group: object
    body: object
    seat: float = 0
    lift: float = 0
    drop: float = 0
    head: float = 0
    sockets: dict = field(default_factory=dict)

    def world(self, at, yaw):
        """The instance transform and both wrist sockets in scene metres."""
        place = Matrix.Translation(V(at) + V((0, 0, self.lift))) @ Matrix.Rotation(
            yaw, 4, "Z"
        )
        return place, {s: place @ m for s, m in self.sockets.items()}


def settle(scene, group, rig, b, seat):
    """Lower the hips until the bent garment meets the chair, or lift the child."""
    chair = Chair(seat)
    natural = pose_legs(scene, group, rig, b, chair)
    for _ in range(4):
        if natural - seat[2] <= TOLERANCE:
            break
        b.drop += (natural - seat[2]) / b.height
        require(b.drop <= DROP, f"{b.person['id']}: seat {seat[2]} is too low")
        natural = pose_legs(scene, group, rig, b, chair)
    require(natural - seat[2] <= TOLERANCE, f"{b.person['id']}: seat not reached")
    return max(0, seat[2] - natural), natural


def posed(
    scene,
    key,
    pose="stand",
    *,
    seat=None,
    grips=None,
    table=None,
    outfit=None,
    look=None,
    turn=None,
    name=None,
):
    """Build one baked person. `seat` is (width, depth, height) in metres."""
    b = catalog(outfit)[key]
    result = Posed(None, b)

    def bake(group, rig, body):
        if seat:
            lift, natural = settle(scene, group, rig, body, seat)
            result.lift, result.seat, result.drop = (
                lift,
                natural + lift,
                body.drop * body.height,
            )
        offset = sit_offset(body) if seat else V()
        if pose == "tea":
            require(seat and table, "tea needs a chair and a table")
            p = tea(body, 1)
            shift = V((0, 0, (table - result.lift) / body.height - desk(body)))
            p.props = {"Cup": (p.props["Cup"][0] + shift, Q())}
            for g in p.hands.values():
                g.wrist += shift - offset
        else:
            right, left, gaze, head = POSES["counter" if grips else pose]
            p = Pose({-1: right(body, -1), 1: left(body, 1)}, {}, gaze, head)
        if grips:
            # Metric bar positions, relative to the seated origin on the floor.
            for s, at in grips.items():
                palm = V((0, 0.05, 0.045)) * body.height
                p.hands[s] = Grip(
                    (V(at) + palm - V((0, 0, result.lift))) / body.height - offset,
                    down(0.45),
                    0.9,
                    62,
                    0.8,
                )
        if look is not None:
            p.look = look
        if turn is not None:
            p.turn = turn
        fit_tea_sleeves(group, body, seated=bool(seat))
        for o in group.objects:
            if seat and role(o) == "Apron":
                apron_fold(o, body)
                o.data.shape_keys.animation_data_clear()
                o.data.shape_keys.key_blocks["Lap"].value = 1
                o.data.shape_keys.key_blocks["Stride"].value = 0
        poles = {s: V((s * 1.3, 0.55, -1.1)) for s in SIDES}
        perform(
            group,
            rig,
            body,
            "tea" if pose == "tea" else "rest",
            [p],
            0,
            poles=poles,
            start=SMILE,
        )
        result.head = (1 - body.r + offset.z) * body.height
        for s, g in p.hands.items():
            m = (
                Matrix.Translation((g.wrist + offset) * body.height)
                @ g.rot.to_matrix().to_4x4()
            )
            result.sockets[s] = m
        if p.props:
            result.sockets["cup"] = Matrix.Translation(p.props["Cup"][0] * body.height)

    result.group = build_person(scene, b, performance=bake)
    if name:
        result.group.name = name
    return result


def rider(scene, key, record, **options):
    """Seat one person on a vehicle record from its inventory anchors."""
    a = record["anchors"]
    seat, foot = V(a["seat"]), V(a["foot_left"])
    bars = {1: V(a["grip_left"]), -1: V(a["grip_right"])}
    b = catalog(options.get("outfit"))[key]
    shoulder, elbow, wrist = b.arm(1)
    reach = ((elbow - shoulder).length + (wrist - elbow).length) * b.height
    # Short arms sit further forward on the same saddle.
    at = V((0, min(seat.y, bars[1].y + 0.86 * reach), foot.z))
    grips = {s: bars[s] - at for s in SIDES}
    size = (0.3, 0.36, seat.z - foot.z)
    return posed(scene, key, seat=size, grips=grips, **options), at


def place(scene, person, at, yaw=0):
    matrix, sockets = person.world(at, yaw)
    o = bpy.data.objects.new(person.group.name, None)
    o.instance_type = "COLLECTION"
    o.instance_collection = person.group
    o.matrix_world = matrix
    o.empty_display_size = 0.15
    scene.collection.objects.link(o)
    return o, sockets
