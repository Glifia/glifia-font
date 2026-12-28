"""Shared tools for the tests: the built fonts, text shaping and the ink of a glyph."""
from functools import cache
from pathlib import Path

import numpy as np
import uharfbuzz as hb
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.basePen import BasePen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ("Sans", "Mono", "Serif")
VARIABLE = sorted((ROOT / "fonts").glob("*/variable/*.ttf"))
STATIC = sorted((ROOT / "fonts").glob("*/ttf/*.ttf"))
ROWS = np.arange(-500, 2000, 20.0)


def variable(name):
    return ROOT / "fonts" / name.split("-")[0] / "variable" / f"{name}[wght].ttf"


@cache
def opened(path):
    return TTFont(path)


@cache
def _shaper(path, weight):
    font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
    if weight:
        font.set_variations({"wght": weight})
    return font


def shape(path, text, weight=None, **features):
    """Glyph name and position of every glyph the text turns into."""
    font = _shaper(path, weight); buffer = hb.Buffer(); buffer.add_str(text); buffer.guess_segment_properties(); hb.shape(font, buffer, features)
    return [(font.glyph_to_string(info.codepoint), position) for info, position in zip(buffer.glyph_infos, buffer.glyph_positions)]


class EdgePen(BasePen):
    """Collects the outline as short straight pieces."""
    def __init__(self, glyphs):
        super().__init__(glyphs); self.pieces = []
    def _moveTo(self, point): self.first = self.last = point
    def _lineTo(self, point): self.pieces.append((self.last, point)); self.last = point
    def _closePath(self): self._lineTo(self.first)
    def _curveToOne(self, a, b, c):
        start = self.last
        for t in np.linspace(.125, 1, 8):
            self._lineTo(tuple((1 - t) ** 3 * p + 3 * t * (1 - t) ** 2 * q + 3 * t * t * (1 - t) * r + t ** 3 * s for p, q, r, s in zip(start, a, b, c)))


@cache
def edges(path, name, weight=None):
    """Leftmost and rightmost ink of a glyph on every row of ROWS."""
    glyphs = opened(path).getGlyphSet(location={"wght": weight} if weight else None); pen = EdgePen(glyphs); glyphs[name].draw(pen)
    left, right = np.full(len(ROWS), 1e5), np.full(len(ROWS), -1e5)
    for (x0, y0), (x1, y1) in pen.pieces:
        if y0 == y1:
            row = round((y0 - ROWS[0]) / 20)
            if 0 <= row < len(ROWS): left[row] = min(left[row], x0, x1); right[row] = max(right[row], x0, x1)
            continue
        hit = (ROWS >= min(y0, y1)) & (ROWS <= max(y0, y1)); x = x0 + (x1 - x0) * (ROWS[hit] - y0) / (y1 - y0)
        left[hit] = np.minimum(left[hit], x); right[hit] = np.maximum(right[hit], x)
    return left, right


def ink(path, name, weight):
    """Area of a glyph. Overlaps count twice, the same at every weight."""
    glyphs = opened(path).getGlyphSet(location={"wght": weight}); pen = AreaPen(glyphs); glyphs[name].draw(pen)
    return abs(pen.value)
