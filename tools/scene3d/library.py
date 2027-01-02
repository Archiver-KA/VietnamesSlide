"""Publish one manifest family, or preview a few of its assets.

Each family names its source files and its Python modules in manifest.json.
A module exposes `MAKE`, a mapping from asset key to `make(m, spec)`.
"""

import argparse
from fnmatch import fnmatch
from importlib import import_module
from pathlib import Path

from contract import read, require
from kit import WORLD, publish, sources


def family(name):
    rules = read(WORLD / "manifest.json")
    require(name in rules and rules[name].get("modules"), "unknown family: " + name)
    rule = rules[name]
    make = {}
    for module in rule["modules"]:
        part = import_module(module).MAKE
        require(not make.keys() & part.keys(), "duplicate maker in " + module)
        make.update(part)
    return rule, sources(*rule["sources"]), make


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family")
    parser.add_argument("folder", type=Path)
    parser.add_argument("--only", nargs="+", help="Keys or patterns to preview")
    parser.add_argument("--columns", type=int, default=8)
    parser.add_argument("--tile", type=int, default=250)
    args = parser.parse_args()
    rule, specs, make = family(args.family)
    if args.only:
        specs = {
            k: v for k, v in specs.items() if any(fnmatch(k, p) for p in args.only)
        }
        require(specs, "nothing matches")
        make = {k: make[k] for k in specs}
    publish(
        args.folder.resolve(),
        args.family,
        rule["name"],
        specs,
        make,
        columns=min(args.columns, len(specs)),
        tile=args.tile,
    )


if __name__ == "__main__":
    main()
