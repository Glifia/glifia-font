"""Draw the images of the README from the built fonts: documentation/specimen-{light,dark}.svg.

    uv run scripts/specimen.py
"""
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT, MARGIN = 1200, 760, 56
# Family, weight, size, baseline, text, softer colour
LINES = [
    ("Sans", 700, 132, 150, "Glifia Sans", False),
    ("Sans", 400, 30, 206, "Clear shapes for interfaces, from Thin to Black. 0123456789", True),
    ("Mono", 700, 104, 340, "Glifia Mono", False),
    ("Mono", 400, 30, 396, "a !== b && c >= 0 ? x => y : [...z] |> f -> ok", True),
    ("Serif", 700, 132, 540, "Glifia Serif", False),
    ("Serif", 400, 34, 598, "¿Y los números? 2, 5 y 7 conviven con el texto, y con & § €.", True),
]
COLOURS = {"light": ("#0a0a0a", "#5c5c5c"), "dark": ("#fafafa", "#a3a3a3")}


def outline(family, weight, size, x, y, text):
    """SVG path of a shaped line of text."""
    path = ROOT / "fonts" / f"Glifia{family}" / "variable" / f"Glifia{family}[wght].ttf"
    font, shaper = TTFont(path), hb.Font(hb.Face(hb.Blob.from_file_path(str(path)))); shaper.set_variations({"wght": weight})
    buffer = hb.Buffer(); buffer.add_str(text); buffer.guess_segment_properties(); hb.shape(shaper, buffer)
    glyphs = font.getGlyphSet(location={"wght": weight}); scale = size / font["head"].unitsPerEm; pen = SVGPathPen(glyphs, lambda number: f"{number:.1f}".rstrip("0").rstrip("."))
    for info, position in zip(buffer.glyph_infos, buffer.glyph_positions):
        glyphs[shaper.glyph_to_string(info.codepoint)].draw(TransformPen(pen, (scale, 0, 0, -scale, x + position.x_offset * scale, y - position.y_offset * scale)))
        x += position.x_advance * scale
    assert x <= WIDTH - MARGIN / 2, f"{text!r} does not fit"
    return pen.getCommands()


def main():
    folder = ROOT / "documentation"; folder.mkdir(exist_ok=True)
    weights = [("Sans", weight, 40, MARGIN + i * 121, 700, "Ag&9") for i, weight in enumerate(range(100, 1000, 100))]
    drawn = [(outline(family, weight, size, MARGIN, y, text), soft) for family, weight, size, y, text, soft in LINES] + [(outline(*item), False) for item in weights]
    for theme, colours in COLOURS.items():
        paths = "\n".join(f'<path fill="{colours[soft]}" d="{commands}"/>' for commands, soft in drawn)
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="Glifia Sans, Glifia Mono and Glifia Serif">\n{paths}\n</svg>\n'
        (folder / f"specimen-{theme}.svg").write_text(svg, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
