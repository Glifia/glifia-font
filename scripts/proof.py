"""Write out/proof.html: every glyph, spacing and feature that changed between two builds, before and after.

    uv run scripts/proof.py path/to/old/fonts        # against fonts/
"""
import argparse
import base64
import html
import io
import string
from itertools import product
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = {
    "Mono": "const sum = (a, b) => a !== b && a >= 0 ? a ?? b : [...list]; // -> 1,569.23",
    "Sans": "Jesús pagó $4,235.69 el 27 de agosto. ¿Quién gana? Quick & jagged glyphs.",
    "Serif": "“El blanco pesa tanto como el trazo”, escribió Íñigo en 1956. ¿Sí? & § fi fl",
}
TEXT = string.ascii_letters + string.digits + string.punctuation + "áéíñü¿¡“”’–—"
SHOWN = 200      # texts drawn per font; the page says how many more there are
STYLE = """
body { margin: 32px; background: #fff; color: #0a0a0a; font: 14px/1.5 system-ui, sans-serif; }
h2 { margin: 40px 0 8px; } p { margin: 4px 0; }
.sample { font-size: 26px; line-height: 1.4; } .before { color: #888; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 12px; margin-top: 16px; }
.grid div { border: 1px solid #ddd; border-radius: 8px; padding: 10px; } .grid span { font-size: 44px; line-height: 1.3; margin-right: 10px; } small { display: block; color: #666; font-family: monospace; }
"""


def shapes(font, weight):
    """Outline and advance of every glyph at a weight."""
    glyphs = font.getGlyphSet(location={"wght": weight}); result = {}
    for name in font.getGlyphOrder():
        pen = DecomposingRecordingPen(glyphs); glyphs[name].draw(pen); result[name] = (glyphs[name].width, pen.value)
    return result


def changes(before, after):
    """Glyph name -> first weight where it differs."""
    axis, = after["fvar"].axes; found = {}
    for weight in (400, axis.minValue, axis.maxValue):
        old, new = shapes(before, weight), shapes(after, weight)
        for name in new:
            if name not in found and old.get(name) != new[name]: found[name] = int(weight)
    return found


def shaper(path):
    """Function that turns a text into glyph names and positions."""
    font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))

    def shape(text, weight, **features):
        font.set_variations({"wght": weight}); buffer = hb.Buffer(); buffer.add_str(text); buffer.guess_segment_properties(); hb.shape(font, buffer, features)
        # Positions without the width of each glyph: a wider letter is not a change of spacing.
        return [(font.glyph_to_string(i.codepoint), p.x_advance - font.get_glyph_h_advance(i.codepoint), p.x_offset, p.y_offset) for i, p in zip(buffer.glyph_infos, buffer.glyph_positions)]
    return shape


def behaviour(before, after, axis, tags, characters):
    """Texts that turn into other glyphs or positions: (text, weight, feature)."""
    found = []
    for weight in (400, axis.minValue, axis.maxValue):
        found += [(text, int(weight), "") for text in map("".join, product(TEXT, repeat=2)) if before(text, weight) != after(text, weight)]
    pairs = {text for text, _, _ in found}
    runs = [text for a, b in product(string.punctuation, repeat=2) for text in (a * 3 + b, a + b * 3)]
    for text in [*map("".join, product(string.punctuation, repeat=3)), *runs]:
        if text[:2] not in pairs and text[-2:] not in pairs and before(text, 400) != after(text, 400): found.append((text, 400, ""))
    symbols = [*characters, *map("".join, product(string.punctuation + "0", repeat=2))]
    for tag in sorted(tags):
        found += [(text, 400, tag) for text in symbols if before(text, 400, **{tag: True}) != after(text, 400, **{tag: True})]
    return list({(text, tag): (text, weight, tag) for text, weight, tag in reversed(found)}.values())[::-1]


def tags(font):
    return {record.FeatureTag for table in ("GSUB", "GPOS") if table in font for record in font[table].table.FeatureList.FeatureRecord}


def face(name, font):
    data = io.BytesIO(); font.flavor = "woff2"; font.save(data); axis, = font["fvar"].axes
    return f'@font-face {{ font-family: "{name}"; font-weight: {axis.minValue:.0f} {axis.maxValue:.0f}; src: url(data:font/woff2;base64,{base64.b64encode(data.getvalue()).decode()}); }}\n'


def section(number, path, before, after, moved):
    found = changes(before, after); removed = [name for name in before.getGlyphOrder() if name not in after.getGlyphOrder()]; characters = {}
    for code, name in after.getBestCmap().items(): characters.setdefault(name, chr(code))
    family = next(f for f in SAMPLES if f in path.stem); parts = [f"<h2>{html.escape(path.stem)}</h2><p>{len(found)} glyphs changed, {len(removed)} removed, {len(moved)} texts with other spacing or features</p>"]
    for weight in (400, 700):
        for kind in ("before", "after"):
            parts.append(f'<p class="sample {kind}" style="font-family:{kind}{number};font-weight:{weight}">{html.escape(SAMPLES[family])}</p>')
    parts.append('<div class="grid">')
    for name, weight in found.items():
        if name not in characters: continue
        shown = html.escape(characters[name])
        parts.append(f'<div style="font-weight:{weight}"><span class="before" style="font-family:before{number}">{shown}</span><span style="font-family:after{number}">{shown}</span><small>{name} · {weight}</small></div>')
    parts.append("</div>")
    if hidden := [name for name in found if name not in characters]:
        parts.append(f"<p>Also changed, without a character of their own: {html.escape(', '.join(hidden))}</p>")
    if removed:
        parts.append(f"<p>Removed: {html.escape(', '.join(removed))}</p>")
    if moved:
        parts.append(f'<h3>Spacing and features</h3><p>{f"First {SHOWN} of {len(moved)}" if len(moved) > SHOWN else "All"}</p><div class="grid">')
        for text, weight, tag in moved[:SHOWN]:
            shown, setting = html.escape(text), f"font-feature-settings:'{tag}'" if tag else ""
            parts.append(f'<div style="font-weight:{weight};{setting}"><span class="before" style="font-family:before{number}">{shown}</span><span style="font-family:after{number}">{shown}</span><small>{shown} · {weight} {tag}</small></div>')
        parts.append("</div>")
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Compare two builds of the Glifia fonts.")
    parser.add_argument("before", type=Path, help="fonts folder of the old build"); parser.add_argument("after", type=Path, nargs="?", default=ROOT / "fonts")
    options = parser.parse_args(); faces, body = [], []
    for number, path in enumerate(sorted(options.after.glob("*/variable/*.ttf"))):
        old = options.before / path.relative_to(options.after)
        if not old.exists():
            body.append(f"<h2>{html.escape(path.stem)}</h2><p>New font: nothing to compare with.</p>"); continue
        before, after = TTFont(old), TTFont(path); axis, = after["fvar"].axes
        moved = behaviour(shaper(old), shaper(path), axis, tags(before) | tags(after), [chr(code) for code in after.getBestCmap()])
        body.append(section(number, path, before, after, moved)); faces += [face(f"before{number}", before), face(f"after{number}", after)]
    if not body:
        parser.error(f"no variable fonts in {options.after}")
    out = ROOT / "out" / "proof.html"; out.parent.mkdir(exist_ok=True)
    out.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Glifia proof</title><style>{"".join(faces)}{STYLE}</style><h1>Before (grey) and after (black)</h1>{"".join(body)}</html>', encoding="utf-8", newline="\n")
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
