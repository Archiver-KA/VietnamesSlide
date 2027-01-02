"""Publish soil-anchored Blender plants as native collection assets."""

import argparse
from pathlib import Path

import bpy
from contract import SOURCE, number, read, require
from ensemble import setup
from flora_species import specimen
from room_library import write_json
from street_catalog import catalogue

CONFIG = SOURCE / "world-v1/flora.json"
COLS = 6


def rows(config):
    for key, record in config.items():
        require(
            len(record["variants"]) == 3
            and record["name"]
            and record["cue"]
            and record["use"],
            key,
        )
        for j, variant in enumerate(record["variants"]):
            name, height, radius, density = variant
            require(
                name
                and all(number(x) for x in (height, radius, density))
                and 0.15 <= height <= 12
                and 0.1 <= radius <= 1
                and 0.5 <= density <= 1.5,
                key,
            )
            yield f"{key}_{j + 1}", key, record, j, variant


def make(folder, config):
    scene = setup()
    scene.view_settings.exposure = -0.78
    groups = {}
    inventory = {}
    for uid, key, record, j, variant in rows(config):
        g = bpy.data.collections.new("EV.Flora." + uid)
        scene.collection.children.link(g)
        groups[uid] = g
        bounds = specimen(key, j, variant).publish(g, variant[1])
        g.asset_mark()
        label = record["name"] + " · " + variant[0]
        g.asset_data.description = label + " — " + record["cue"]
        for tag in ("Easy Viet", "Việt Nam", record["name"]):
            g.asset_data.tags.new(tag)
        g["key"] = uid
        g["heightM"] = variant[1]
        inventory[uid] = {
            "name": record["name"],
            "species": key,
            "variant": variant[0],
            "cue": record["cue"],
            "use": record["use"],
            "heightM": variant[1],
            "collection": g.name,
            "bounds": bounds,
            "mount": "soil",
        }
    write_json(folder / "inventory.json", inventory)
    catalogue(
        folder,
        scene,
        groups,
        inventory,
        columns=COLS,
        title="Cây Việt Nam",
        library="flora-library",
        pitch=16,
        tile=270,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    args = parser.parse_args()
    folder = args.folder.resolve()
    folder.mkdir(parents=True, exist_ok=False)
    make(folder, read(CONFIG))
