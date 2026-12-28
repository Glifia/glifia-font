"""Write out/proof.html: every glyph that changed between two builds, before and after.

    uv run scripts/proof.py path/to/old/fonts        # against fonts/
"""
import argparse
import base64
import html
import io
from pathlib import Path

from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = {
    "Mono": "const sum = (a, b) => a !== b && a >= 0 ? a ?? b : [...list]; // -> 1,569.23",
    "Sans": "Jesús pagó $4,235.69 el 27 de agosto. ¿Quién gana? Quick & jagged glyphs.",
    "Serif": "“El blanco pesa tanto como el trazo”, escribió Íñigo en 1956. ¿Sí? & § fi fl",
}
STYLE = """
body { margin: 32px; background: #fff; color: #0a0a0a; font: 14px/1.5 system-ui, sans-serif; }
h2 { margin: 40px 0 8px; } p { margin: 4px 0; }
.sample { font-size: 26px; line-height: 1.4; } .before { color: #888; }
.grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); gap: 12px; margin-top: 16px; }
.grid div { border: 1px solid #ddd; border-radius: 8px; padding: 10px; } .grid span { font-size: 44px; line-height: 1.3; margin-right: 10px; } small { display: block; color: #666; }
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


def face(name, font):
    data = io.BytesIO(); font.flavor = "woff2"; font.save(data); axis, = font["fvar"].axes
    return f'@font-face {{ font-family: "{name}"; font-weight: {axis.minValue:.0f} {axis.maxValue:.0f}; src: url(data:font/woff2;base64,{base64.b64encode(data.getvalue()).decode()}); }}\n'


def section(number, path, before, after):
    found = changes(before, after); characters = {}
    for code, name in after.getBestCmap().items(): characters.setdefault(name, chr(code))
    family = next(f for f in SAMPLES if f in path.stem); parts = [f"<h2>{html.escape(path.stem)}</h2><p>{len(found)} glyphs changed</p>"]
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
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser(description="Compare two builds of the Glifia fonts.")
    parser.add_argument("before", type=Path, help="fonts folder of the old build"); parser.add_argument("after", type=Path, nargs="?", default=ROOT / "fonts")
    options = parser.parse_args(); faces, body = [], []
    for number, path in enumerate(sorted(options.after.glob("*/variable/*.ttf"))):
        old = options.before / path.relative_to(options.after)
        if not old.exists():
            body.append(f"<h2>{html.escape(path.stem)}</h2><p>New font: nothing to compare with.</p>"); continue
        before, after = TTFont(old), TTFont(path); body.append(section(number, path, before, after)); faces += [face(f"before{number}", before), face(f"after{number}", after)]
    if not body:
        parser.error(f"no variable fonts in {options.after}")
    out = ROOT / "out" / "proof.html"; out.parent.mkdir(exist_ok=True)
    out.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>Glifia proof</title><style>{"".join(faces)}{STYLE}</style><h1>Before (grey) and after (black)</h1>{"".join(body)}</html>', encoding="utf-8", newline="\n")
    print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
