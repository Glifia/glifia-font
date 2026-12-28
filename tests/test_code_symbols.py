"""Programming symbols of Glifia Mono: which ones join, which ones stay plain, and how they move."""
import numpy as np
import pytest
from helpers import edges, variable
from helpers import shape as shape_text

PATHS = [variable("GlifiaMono"), variable("GlifiaMono-Italic")]
pytestmark = pytest.mark.parametrize("path", PATHS, ids=lambda path: path.stem)
BASE = {"-": "hyphen", "=": "equal", ">": "greater", "<": "less", "!": "exclam", "|": "bar", "*": "asterisk", "/": "slash", "1": "one", "x": "x", "[": "bracketleft", "]": "bracketright", "#": "numbersign", "+": "plus"}


def shape(path, text, **features): return shape_text(path, text, **features)
def names(path, text, **features): return " ".join(name for name, _ in shape(path, text, **features))


JOINED = {
    "==": "equal.start equal.end", "===": "triple.start triple.mid triple.end", "!=": "unequal.start equal.last", "!==": "triple.open untriple.mid triple.last",
    "=>": "equal.open double.right", "==>": "equal.open equal.mid double.right", "<=>": "double.left equal.mid double.right",
    "<=": "blank wide.lessequal", ">=": "blank wide.greaterequal", "|>": "blank triangle.right", "<|": "blank triangle.left",
    "->": "dash.start arrow.right", "<-": "arrow.left dash.end", "<->": "arrow.left dash.mid arrow.right",
    "------>": "dash.start " + "dash.mid " * 5 + "arrow.right", "<------": "arrow.left " + "dash.mid " * 5 + "dash.end",
    "||>": "bar.near blank triangle.right", "<||": "blank triangle.left bar.nearleft", "|||>": "bar.nearer bar.near blank triangle.right", "<|||": "blank triangle.left bar.nearleft bar.nearerleft",
    "===>": "equal.open equal.mid equal.mid double.right", "=====>": "equal.open " + "equal.mid " * 4 + "double.right", "<===": "double.left equal.mid equal.mid equal.last", "<=====": "double.left " + "equal.mid " * 4 + "equal.last", "<===>": "double.left equal.mid equal.mid equal.mid double.right",
    "<==": "double.left equal.mid equal.last", "<==>": "double.left equal.mid equal.mid double.right", "|=>": "double.bar equal.mid double.right", "<=|": "double.left equal.mid double.barleft",
    ">=>": "tail.right equal.mid double.right", "<=<": "double.left equal.mid tail.left", "<>": "diamond.left diamond.right",
    "##": "numbersign.start numbersign.end", "####": "numbersign.start numbersign.inner numbersign.inner numbersign.end", "++": "plus.start plus.end", "+++": "plus.start plus.inner plus.end",
    "|-": "tee.right dash.end", "-|": "dash.start tee.left", "|->": "tee.right dash.mid arrow.right", "<-|": "arrow.left dash.mid tee.left",
    "|---|--|": "tee.right.open dash.inner dash.inner dash.inner tee.both.open dash.inner dash.inner tee.left.open",
    "--": "dash.first dash.last", "---": "dash.first dash.inner dash.last",
}


@pytest.mark.parametrize("text", JOINED)
def test_joins(path, text): assert names(path, text) == JOINED[text]


@pytest.mark.parametrize("text", JOINED)
def test_calt_off_restores_plain_characters(path, text): assert names(path, text, calt=False) == " ".join(BASE[c] for c in text)


@pytest.mark.parametrize("text, joined", [(">=-1", ">="), ("==-1", "=="), ("!=-1", "!="), ("===-1", "===")])
def test_joins_before_a_negative_number(path, text, joined): assert names(path, text) == JOINED[joined] + " hyphen one"


@pytest.mark.parametrize("feature", ["zero", "ss01", "ss02", "case"])
@pytest.mark.parametrize("text", JOINED)
def test_joins_with_other_features_on(path, text, feature): assert names(path, text, **{feature: True}) == JOINED[text]


@pytest.mark.parametrize("text, plain", [("x<-0", "x less hyphen zero.zero"), ("-a|-b", "hyphen a.ss02 bar hyphen b"), ("-h|--l", "hyphen h bar dash.first dash.last l.ss01")])
def test_alternates_do_not_create_joins(path, text, plain): assert names(path, text, zero=True, ss01=True, ss02=True) == plain


@pytest.mark.parametrize("text, plain", [("x<-1", "x less hyphen one"), ("=====", "equal " * 5), ("x[x]", "x bracketleft x bracketright"), ("<<-x", "less less hyphen x"), ("x=-1", "x equal hyphen one"), ("===>>", "equal equal equal greater greater")])
def test_stays_plain(path, text, plain): assert names(path, text) == plain.strip()


@pytest.mark.parametrize("text", ["-h|--help", "-a|-b", "a|-1", "x-|y"])
def test_options_and_alternatives_keep_the_plain_bar(path, text): assert "bar" in names(path, text).split() and "tee" not in names(path, text)


GATHERED = ("... ..= ..< &&= ||= ??= **= //= >>= <<= >>>= <$> <*> <+> <|> </> <~> <~~ ~~> =!= =:= =/= ::= !!= <:< :?> <<~ =>> =<< >>- -<< _|_ {!! !!} <?= "
            "&&& ||| *** ::: ;;; ??? #: #= #? #( #{ $> *> +> .? :< :> :? <$ <* <+ <: =: >: >- -< >] ?: ?= -~ ~- ]# [< [| |] {| |} /\\ \\/ ~~ __ ?. {{-- --}} <!-- ->> <-< >->").split()


@pytest.mark.parametrize("text", GATHERED)
def test_gathered_symbols_move_together(path, text):
    moved = [p.x_offset for _, p in shape(path, text)]
    assert any(moved) and max(map(abs, moved)) <= 500, moved


@pytest.mark.parametrize("text", GATHERED)
def test_gathered_symbols_move_together_in_capitals(path, text):
    assert [p.x_offset for _, p in shape(path, text, case=True)] == [p.x_offset for _, p in shape(path, text)]


@pytest.mark.parametrize("text, done", [("- [x] a", True), ("* [X] a", True), ("- [ ] a", False)])
def test_task_boxes(path, text, done): assert names(path, text).split()[2:5] == ["blank", "task.done" if done else "task.open", "blank"]


SAMPLES = """fn f(x: &str) -> Result<u8, E> { match x { 0..=9 => Ok(1), _ => x::<T>()? } } #[derive(Debug)] #![no_std] /// doc
<?php $a->b ?? $c?->d; $x .= 1; $a <=> $b; use A\\B; fn() => null; ?>  <?= $x ?>
const f = async (...a) => a?.b ?? c; a ??= b; a >>> 2; a === b && c !== d || e; /** doc */ `${x}`
ch <- v; x := <-ch; for i := 0; i < 10; i++ { a &^= b }
[[bin]] name = "x" # c    <?xml version="1.0"?> <!-- c --> <a:b/> </a>
.a > .b::before { --gap: 10px; color: #fff !important; } /* c */
Get-Item | ? { $_ -eq 1 } <# c #> @{a=1} [int]::Max    #!/bin/sh a=$(b) >> f 2>&1; [[ a =~ b ]] ;; <<< x
a ~> b |> c <| d <> e ** f // g ++ h -- i"""


def test_every_character_keeps_its_cell(path):
    for line in SAMPLES.splitlines():
        shaped = shape(path, line)
        assert len(shaped) == len(line) and {p.x_advance for _, p in shaped} == {1200}, line


def test_doc_comment_asterisks_share_one_height(path):
    heights = {p.y_offset for n, p in shape(path, "/** * **/ a * b") if n == "asterisk"}
    assert heights == {0}


@pytest.mark.parametrize("text", ["10:30", "1920x1080", "0xFF"])
def test_separator_is_raised_between_figures(path, text):
    raised = [n for n, p in shape(path, text) if p.y_offset > 0]
    assert raised == [{":": "colon", "x": "x"}[next(c for c in text if c in ":x")]]


@pytest.mark.parametrize("text", ["10:30", "1920x1080", "0xFF", "0xa0"])
def test_separator_is_raised_with_the_other_zero(path, text):
    assert [p.y_offset for _, p in shape(path, text, zero=True, ss02=True)] == [p.y_offset for _, p in shape(path, text)]


@pytest.mark.parametrize("text", ["a:b", "max", "10: 3", "0xg"])
def test_separator_stays_down_elsewhere(path, text): assert all(p.y_offset == 0 for _, p in shape(path, text))


@pytest.mark.parametrize("weight", (100, 400, 900))
def test_gathered_symbols_do_not_touch(path, weight):
    touching = []
    for text in GATHERED:
        run = shape_text(path, text, weight)
        for (a, first), (b, second) in zip(run, run[1:]):
            if "." in a and "." in b: continue      # pieces of one arrow overlap on purpose
            gap = edges(path, b, weight)[0] + first.x_advance + second.x_offset - first.x_offset - edges(path, a, weight)[1]
            if np.min(gap) < 4: touching.append(text)
    assert not touching, " ".join(touching)
