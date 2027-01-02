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


STREET = {
    "title": "Góc phố Sài Gòn",
    "family": "street",
    "library": "Hạ tầng đường phố",
    "dimensions": "Kích thước bao theo trục X × Y × Z.",
    "unit": "module",
    "footer": "Giai đoạn 17 · Các mặt tiền là phông tạm. Dùng cùng thư mục cho saigon.blend và street-library.blend.",
    "near": "Vy và Minh · Đối chiếu tỉ lệ trên vỉa hè cao 15 cm.",
    "far": "Đường dài 20 m · Ba ô mặt tiền · Sáu vị trí trồng cây.",
}
FLORA = {
    "title": "Góc phố Sài Gòn",
    "family": "flora",
    "library": "Cây Việt Nam",
    "dimensions": "11 loại cây · Chiều cao tính từ mặt đất.",
    "unit": "mẫu",
    "footer": "Giai đoạn 18 · Giữ saigon-green.blend cùng thư mục với street-library.blend và flora-library.blend.",
    "near": "Vy và Minh trước quán cà phê · Bồn hoa giấy bên phải.",
    "far": "Sáu bồn cây quanh Hẻm 18 · Chọn Thư viện để tra cứu từng mẫu.",
}


def review(folder, flora=False):
    inventory = read(folder / "inventory.json")
    template = Path(__file__).with_name("street_review.html").read_text(encoding="utf8")
    styles = "\n".join(
        (ROOT / f).read_text(encoding="utf8")
        for f in ("packages/ui/src/theme.css", "tools/studio/controls.css")
    )
    template = template.replace("/*STYLE*/", styles)
    for key, label in (FLORA if flora else STREET).items():
        template = template.replace("@" + key + "@", label)
    if flora:
        planted = {v["asset"] for v in read(folder / "plants.json").values()}
        template = template.replace(
            "<!--COMPARE-->",
            '<button id="compare" aria-pressed="false">Xem trước khi trồng</button>',
        ).replace(
            "<!--FILTER-->",
            '<button id="filter" aria-pressed="false">Đã trồng</button>',
        )
    for shot in ("saigon", "cafe"):
        attr = ""
        if flora:
            with Image.open(
                ROOT / "assets/reference/street-v1" / (shot + ".png")
            ) as previous:
                attr = f'data-other="{uri(previous)}"'
        template = template.replace("@" + shot + "-before@", attr)
        with Image.open(folder / (shot + ".png")) as im:
            template = template.replace("@" + shot + "@", uri(im))
    cards = []
    with Image.open(folder / "catalog.png") as im:
        cols = 6 if flora else 7
        width = im.width // cols
        for i, (uid, part) in enumerate(inventory.items()):
            x, y = i % cols * width, i // cols * width
            src = uri(im.crop((x, y, x + width, y + width)))
            if flora:
                tag = " data-planted" if uid in planted else ""
                height = str(part["heightM"]).replace(".", ",")
                cards.append(f"""<article{tag}><img alt="" src="{src}"><b>{escape(part["name"])}</b>
<span>{escape(part["variant"])} · {height} m</span>
<small>{escape(part["cue"])}</small><small>{escape(part["use"])}</small>
<small>{escape(part["collection"])}</small></article>""")
                continue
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
    parser.add_argument("--flora", action="store_true")
    args = parser.parse_args()
    review(args.folder, args.flora)
