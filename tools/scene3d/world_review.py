"""Write the offline browser for the film set, its shots and five libraries."""

from html import escape

from world import INDEX, REFERENCE, ROOT, WORLD, read, table


def review():
    index = read(INDEX)
    titles = {
        r["node_id"]: r["title_vi"]
        for r in table("04_MVP_Content_and_Asset_Matrix.csv")
    }
    shots = []
    for shot in read(WORLD / "sets/saigon.json")["shots"]:
        links = [(n, "") for n in shot["lessons"]]
        links += [(n, " · chờ duyệt") for n in shot["practice"]]
        lessons = "".join(
            f"<small>{escape(titles[n] + note)}</small>" for n, note in links
        )
        shots.append(
            f'<article><img loading="lazy" src="../saigon-set/{shot["id"]}.webp" '
            f'alt="{escape(shot["name"])}"><b>{escape(shot["name"])}</b>'
            f"<span>{escape(shot['place'])}</span>{lessons}</article>"
        )
    sheets = []
    for rule in read(WORLD / "manifest.json").values():
        folder = rule["library"].partition("/")[0]
        if (REFERENCE / folder / "catalog.png").exists():
            sheets.append(
                f'<article><img loading="lazy" src="../{folder}/catalog.png" alt="">'
                f"<b>{escape(rule['name'])}</b></article>"
            )
    parts = []
    for item in index.values():
        size = " × ".join(map(str, item["dimensionsMm"]))
        words = len(item["learning"]["vocabularyIds"])
        note = f"{words} từ trong giáo trình" if words else "Chưa có từ liên kết"
        parts.append(
            f"<article><b>{escape(item['nameVi'])}</b><span>{escape(item['group'])}</span>"
            f"<small>{escape(item['collection'])}</small><small>{size} mm</small>"
            f"<small>{note}</small></article>"
        )
    html = (ROOT / "tools/scene3d/world_review.html").read_text(encoding="utf8")
    styles = "\n".join(
        (ROOT / f).read_text(encoding="utf8")
        for f in ("packages/ui/src/theme.css", "tools/studio/controls.css")
    )
    for mark, text in (
        ("/*STYLE*/", styles),
        ("<!--SHOTS-->", "".join(shots)),
        ("<!--SHEETS-->", "".join(sheets)),
        ("<!--PARTS-->", "".join(parts)),
    ):
        html = html.replace(mark, text)
    INDEX.with_name("index.html").write_text(html, encoding="utf8")


if __name__ == "__main__":
    review()
