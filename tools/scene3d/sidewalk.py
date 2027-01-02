"""Phase 19 · Vietnamese pavement furniture, vendor carts and street food."""

import sidewalk_carts
import sidewalk_goods
import sidewalk_seats
from kit import cli, publish, sources
from room_library import write_json
from sidewalk_fit import measure

FILES = (
    "furniture/chairs.json",
    "furniture/tables.json",
    "vehicles/carts.json",
    "props/street-food.json",
)
MAKE = {**sidewalk_seats.MAKE, **sidewalk_carts.MAKE, **sidewalk_goods.MAKE}


if __name__ == "__main__":
    folder, args = cli(__doc__)
    publish(folder, "sidewalk", "Vỉa hè", sources(*FILES), MAKE, sheet=not args.draft)
    write_json(folder / "fits.json", measure())
