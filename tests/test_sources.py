"""The masters of a family must match point by point, or the weights in between break."""
import pytest
import ufoLib2
from fontTools.designspaceLib import DesignSpaceDocument
from helpers import FAMILIES, ROOT


def masters(family):
    space = DesignSpaceDocument.fromfile(ROOT / "sources" / f"Glifia{family}" / f"Glifia{family}.designspace")
    return {source.styleName: ufoLib2.Font.open(source.path) for source in space.sources}


def structure(glyph):
    """Everything of a glyph that has to be equal in all masters."""
    return ([[point.segmentType for point in contour] for contour in glyph], [part.baseGlyph for part in glyph.components],
            sorted(anchor.name for anchor in glyph.anchors), sorted(glyph.unicodes))


@pytest.mark.parametrize("family", FAMILIES)
def test_masters_match(family):
    first, *others = masters(family).items()
    for style, font in others:
        assert set(font.keys()) == set(first[1].keys()), f"{first[0]} and {style} have different glyphs"
        different = [glyph.name for glyph in font if structure(glyph) != structure(first[1][glyph.name])]
        assert not different, f"{first[0]} and {style} differ in: {' '.join(different)}"


@pytest.mark.parametrize("family", FAMILIES)
def test_families_share_their_heights(family):
    for font in masters(family).values():
        info = font.info
        assert (info.unitsPerEm, info.xHeight, info.capHeight, info.ascender, info.descender) == (2000, 1100, 1400, 1490, -400)


def test_mono_masters_have_one_width():
    for font in masters("Mono").values():
        assert {glyph.width for glyph in font} <= {0, 1200}


@pytest.mark.parametrize("family", FAMILIES)
def test_masters_share_their_features(family):
    assert len({font.features.text for font in masters(family).values()}) == 1
