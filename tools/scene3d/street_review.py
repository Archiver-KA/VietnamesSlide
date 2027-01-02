"""Pack a standalone shot and asset browser from the street export."""

import argparse
from base64 import b64encode
from html import escape
from io import BytesIO
from pathlib import Path

from contract import read
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]


def uri(image):
    buf = BytesIO()
    image.save(buf, "WEBP", quality=94)
    return "data:image/webp;base64," + b64encode(buf.getvalue()).decode()


def review(folder):
    inventory = read(folder / "inventory.json")
    template = Path(__file__).with_name("street_review.html").read_text(encoding="utf8")
    styles = "\n".join(
        (ROOT / f).read_text(encoding="utf8")
        for f in ("packages/ui/src/theme.css", "tools/studio/controls.css")
    )
    template = template.replace("/*STYLE*/", styles)
    for shot in ("saigon", "cafe"):
        with Image.open(folder / (shot + ".png")) as im:
            template = template.replace("@" + shot + "@", uri(im))
    cards = []
    with Image.open(folder / "catalog.png") as im:
        cols = 7
        width = im.width // cols
        for i, part in enumerate(inventory.values()):
            x, y = i % cols * width, i // cols * width
            src = uri(im.crop((x, y, x + width, y + width)))
            lo, hi = part["bounds"]
            size = " × ".join(
                str(round((b - a) * 1000)) for a, b in zip(lo, hi, strict=True)
            )
            cards.append(f"""<article><img alt="" src="{src}"><b>{escape(part["name"])}</b>
<small>{escape(part["collection"])}</small><small>{size} mm</small></article>""")
    (folder / "index.html").write_text(
        template.replace("<!--CARDS-->", "".join(cards)), encoding="utf8"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    review(parser.parse_args().folder)
