"""How the fonts behave with real text: features, accents and spacing."""
import string

import numpy as np
import pytest
from helpers import VARIABLE, edges, opened, shape

by_name = lambda path: path.stem
SIGNS = ".,;:!?¿¡()'\"-ñáíüÁÑæ[]{}«»&@#§•~%*+=<>/\\|_$€°ïîĩľťŤđł"


def names(path, text, **features): return [name for name, _ in shape(path, text, **features)]


@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_features(path):
    assert names(path, "1/2", frac=True) == ["one.numr", "fraction", "two.dnom"]
    assert names(path, "0", zero=True) == ["zero.zero"]
    if "Mono" not in path.stem:
        assert len({position.x_advance for _, position in shape(path, "0123456789", tnum=True)}) == 1


@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_typed_accents_sit_over_the_letter(path):
    """x has no accented version, so the accent is placed by the font itself."""
    (letter, first), (mark, second) = shape(path, "x\u0301"); assert (letter, mark) == ("x", "acutecomb")
    left, right = edges(path, letter); accent_left, accent_right = edges(path, mark); shift = first.x_advance + second.x_offset
    assert left.min() < (accent_left.min() + accent_right.max()) / 2 + shift < right.max()
    assert names(path, "i\u0301")[0] != "i"      # the dot gives way to the accent


@pytest.mark.parametrize("weight", (None, 700, 900))
@pytest.mark.parametrize("path", VARIABLE, ids=by_name)
def test_characters_do_not_touch(path, weight):
    cmap = opened(path).getBestCmap(); characters = string.ascii_letters + string.digits + SIGNS; touching = []
    for a in characters:
        for b in characters:
            advance = shape(path, a + b, weight, liga=False, calt=False)[0][1].x_advance
            if np.min(edges(path, cmap[ord(b)], weight)[0] + advance - edges(path, cmap[ord(a)], weight)[1]) < 4: touching.append(a + b)
    assert not touching, " ".join(touching)
