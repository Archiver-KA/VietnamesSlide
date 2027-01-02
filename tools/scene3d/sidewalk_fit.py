"""Measure every pavement seat against the eleven people of phase 16."""

import argparse
from pathlib import Path

import bpy  # noqa: F401  # Registers Blender mathutils.
from articulation import fabric_and_hair
from contract import read
from ensemble import setup
from kit import WORLD
from people import build_person, catalog
from posed import settle
from room_library import write_json


def seats():
    records = read(WORLD / "furniture/chairs.json")
    return {k: tuple(v["seat"]) for k, v in records.items()}


def measure(only=None):
    """Return the hip drop, free foot height and side overhang for each pair."""
    scene = setup()
    report = {}
    for key, b in catalog().items():
        if only and key not in only:
            continue
        rows = {}

        def bake(group, rig, body, rows=rows):
            fabric_and_hair(group, body, walking=False)
            for chair, seat in seats().items():
                body.drop = 0.0
                lift, natural = settle(scene, group, rig, body, seat)
                rows[chair] = {
                    "seat": round(lift + natural, 4),
                    "drop": round(body.drop * body.height, 4),
                    "feet": round(lift, 4),
                    "overhang": round(
                        max(0, body.hip * 1.98 * body.height - seat[0] / 2), 4
                    ),
                }

        build_person(scene, b, performance=bake)
        report[key] = rows
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    write_json(args.out, measure())
