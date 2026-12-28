"""Contents of the built fonts: metrics, names, coverage, weights and web files."""
import json
import re

import pytest
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from glyphsets import unicodes_per_glyphset
from helpers import FAMILIES, ROOT, STATIC, VARIABLE, ink, opened, variable

VERSION = json.loads((ROOT / "packages/font/package.json").read_text(encoding="utf-8"))["version"]
by_name = lambda path: path.stem


def test_every_font_was_built():
    assert (len(VARIABLE), len(STATIC)) == (5, 43), "run `uv run scripts/build.py` first"


@pytest.mark.parametrize("path", VARIABLE + STATIC, ids=by_name)
def test_basics(path):
    font = opened(path); hhea, os2, name = font["hhea"], font["OS/2"], font["name"]
    assert (hhea.ascent, hhea.descent, hhea.lineGap) == (1920, -480, 0) == (os2.sTypoAscender, os2.sTypoDescender, os2.sTypoLineGap)
    assert os2.fsType == 0
    major, minor, patch = map(int, VERSION.split("."))
    assert name.getDebugName(5) == f"Version {major}.{minor * 100 + patch:03d}"
    assert name.getDebugName(0) == "Copyright 2026 Jesús Omar López González"
    assert "Open Font License" in name.getDebugName(13)
    assert bool(os2.fsSelection & 1) == ("Italic" in path.stem) == (font["post"].italicAngle != 0)


@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_covers_the_latin_languages(path):
    missing = set(unicodes_per_glyphset("GF_Latin_Core")) - set(opened(path).getBestCmap()) - {0xAD}
    assert not missing, " ".join(map(chr, missing))
    assert {ord(c) for c in "₡₲₿№"} <= set(opened(path).getBestCmap())


@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_weight_axis(path):
    axis, = opened(path)["fvar"].axes; lightest = 300 if "Serif" in path.stem else 100
    assert (axis.axisTag, axis.minValue, axis.defaultValue, axis.maxValue) == ("wght", lightest, 400, 900)
    assert len(opened(path)["fvar"].instances) == (900 - lightest) // 100 + 1


@pytest.mark.parametrize("path", [p for p in VARIABLE + STATIC if "Mono" in p.stem], ids=by_name)
def test_mono_has_one_width(path):
    assert opened(path)["post"].isFixedPitch
    assert {width for width, _ in opened(path)["hmtx"].metrics.values()} <= {0, 1200}


@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_letters_gain_weight_evenly(path):
    """Halfway between two masters a letter has about half of their ink; a crossed outline does not."""
    font = opened(path); lightest = int(font["fvar"].axes[0].minValue); uneven = []
    for code, name in font.getBestCmap().items():
        if not chr(code).isalnum(): continue
        for low, high in ((lightest, 400), (400, 900)):
            ratio = ink(path, name, (low + high) / 2) / ((ink(path, name, low) + ink(path, name, high)) / 2)
            if abs(1 - ratio) > .07: uneven.append(f"{chr(code)} {ratio:.3f}")
    assert not uneven, ", ".join(uneven)


@pytest.mark.parametrize("family", ["Sans", "Mono"])
def test_symbols_stay_upright_in_italics(family):
    cmap = opened(variable(f"Glifia{family}")).getBestCmap(); upright, italic = (opened(variable(f"Glifia{family}{style}")).getGlyphSet() for style in ("", "-Italic"))
    names = {cmap[ord(c)] for c in "←→↔✓⌘□"} | {"arrowleft.case", "arrowright.case", "arrowboth.case"} | ({"task.open", "task.done"} if family == "Mono" else set())
    for name in names:
        pens = [DecomposingRecordingPen(glyphs) for glyphs in (upright, italic)]
        for pen, glyphs in zip(pens, (upright, italic)): glyphs[name].draw(pen)
        assert pens[0].value == pens[1].value, name


@pytest.mark.parametrize("family", FAMILIES)
def test_web_files(family):
    folder = ROOT / "fonts" / f"Glifia{family}" / "webfonts"; css = (folder / f"glifia-{family.lower()}.css").read_text(encoding="utf-8")
    linked = [name.replace("%5B", "[").replace("%5D", "]") for name in re.findall(r'url\("\./(.+?)"\)', css)]
    styles = 1 if family == "Serif" else 2      # each: variable, and Regular and Bold for old browsers
    assert sorted(name.rsplit(".")[-1] for name in linked) == ["woff"] * 2 * styles + ["woff2"] * styles
    for name in linked:
        assert TTFont(folder / name).flavor == name.rsplit(".")[-1]
    ttf = {path.stem for path in VARIABLE + STATIC if path.stem.startswith(f"Glifia{family}")}
    assert {path.stem for path in folder.glob("*.woff2")} == ttf
