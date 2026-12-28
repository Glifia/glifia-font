---
title: Feature — programming symbols
owner: Jesús Omar López González
sources:
  - sources/GlifiaMono/**/features.fea
  - tests/test_code_symbols.py
verified: 54abec5
status: current
---

# Programming symbols

Glifia Mono changes how typed symbols look without changing the text. Each character stays one glyph in one 1200-unit cell (`test_every_character_keeps_its_cell`). The user-facing list and editor settings are in the [README](../../../README.md#programming-symbols). All of it is in `feature calt` of `features.fea`. Terms: [glossary](../../glossary.md).

## The four cases

| Case | What happens | Examples |
| --- | --- | --- |
| Joined | glyphs are replaced by pieces that connect | `==`, `=>`, `->`, `\|>`, `##` |
| Gathered | same glyphs, moved closer to each other | `::`, `&&`, `??=`, `/*`, `{{` |
| Context-dependent | depends on the neighbours | `\|` as table border, `- [x]`, `10:30`, `0xFF` |
| Plain | left as typed | `x<-1`, `=====`, `<<-x`, `x=-1`, `-h\|--help` |

## Lookup structure

`calt` has 42 lookups, and they run in file order.

| Lookups | Type | Job |
| --- | --- | --- |
| `code_0` to `code_21` | substitution | fixed sequences of `=`, `!`, `<`, `>`, `\|`, longest first (`\|\|\|>` before `==` before `<>`) |
| `long_tips`, `long_right`, `long_left`, `long_start`, `long_end` | substitution | `=` arrows with three or more signs |
| `shaft_right`, `arrow_left`, `arrow_right`, `shaft_start`, `shaft_end` | substitution | dash arrows of any length |
| `dashes`, `chain_numbersign`, `chain_plus` | substitution | runs of `-`, `#`, `+` |
| `tee_bar`, `tee_dash` | substitution | `\|` joined to dashes, as in table lines |
| `task_0`, `task_1`, `task_2` | substitution | `[ ]`, `[x]`, `[X]` after `-` or `*` and a space |
| `closer` | positioning | moves gathered symbols; 123 `pos` rules and 57 `ignore` rules |
| `raise` | positioning | lifts `:` and `x` between figures by 150 units |

Patterns used:

- **One lookup per sequence.** Each `code_N` starts with two `ignore sub` lines, so it does not match inside a longer run, then replaces one glyph at a time, using the previous replacement as context.
- **Two cells, one drawing.** `<=`, `>=`, `|>`, `<|` turn the first character into the empty `blank` glyph; the second glyph draws over both cells.
- **Chains.** `start`, `inner`, `end` (or `first`, `inner`, `last`) pieces extend a run to any length. `shaft_right` is a reverse substitution (`rsub`), so `>` propagates back along the dashes.
- **Word guard.** `tee_bar` keeps `|` plain next to words and options, using the class `@word`.
- **Classes for capitals.** `closer` uses classes such as `@less`, which hold a character and its `.case` form, so gathered symbols move the same with `case` on.
- **Runs in `closer`.** `ignore pos` lines stop a pair or triple rule from applying inside a longer run.

See [flows](flows.md) for one sequence traced step by step.

## Components

```mermaid
flowchart TB
    text["Typed characters"] --> fixed["code_0 to code_21"]
    fixed --> arrows["Long = arrows,<br/>dash arrows"]
    arrows --> chains["dashes and chain lookups"]
    chains --> tee["tee_bar and tee_dash"]
    tee --> task["task lookups"]
    task --> closer["closer (positions)"]
    closer --> raise["raise (positions)"]
    raise --> out["Glyphs and offsets"]
```

## Add or change a symbol

1. Edit `calt` in the Regular `features.fea`, and copy the same text to the Thin and Black masters (`test_masters_share_their_features`).
2. New pieces need a glyph in all three masters with matching points, width 1200 ([data](../typefaces/data.md#invariants-the-tests-enforce)).
3. A joined sequence: put a longer one before the shorter ones it contains, and add `ignore sub` lines for longer runs.
4. A gathered sequence: add a `pos` rule in `closer`. Make the offsets keep the advance unchanged: `calt` only uses x placement and y placement.
5. Add the case to `JOINED` or `GATHERED` in `tests/test_code_symbols.py`, and a plain case to `test_stays_plain` if it has one.
6. Run `uv run scripts/build.py` and `uv run pytest` ([CONTRIBUTING](../../../CONTRIBUTING.md)). The italic is built from the same features.

## Tests that pin it

All in `tests/test_code_symbols.py`, for the upright and the italic variable fonts unless noted.

| Test | Guarantees |
| --- | --- |
| `test_joins` | glyph names for each sequence in `JOINED` |
| `test_calt_off_restores_plain_characters` | turning `calt` off gives the plain glyphs |
| `test_joins_with_other_features_on`, `test_alternates_do_not_create_joins`, `test_gathered_symbols_move_together_in_capitals` | `zero`, `case`, `ss01` and `ss02` do not break or create symbols |
| `test_joins_before_a_negative_number` | `>=-1` joins and keeps the minus |
| `test_stays_plain` | listed cases are not joined |
| `test_options_and_alternatives_keep_the_plain_bar` | `-h\|--help` keeps a plain bar |
| `test_gathered_symbols_move_together` | each `GATHERED` item moves, at most 500 units |
| `test_task_boxes` | open and ticked boxes |
| `test_every_character_keeps_its_cell` | one glyph per character, all 1200 wide, over code samples |
| `test_doc_comment_asterisks_share_one_height` | asterisks in comments are not shifted vertically |
| `test_separator_is_raised_with_the_other_zero`, `test_separator_is_raised_between_figures`, `test_separator_stays_down_elsewhere` | when `:` and `x` are raised |
| `test_gathered_symbols_do_not_touch` | at weights 100, 400, 900, at least 4 units apart |

## Depends on / used by

- Uses: the Mono glyphs ([typefaces](../typefaces/README.md)) and a text shaper that applies `calt`.
- Used by: the Mono fonts made by the [font build](../font-build/README.md).

## Design choices

- **`=` arrows grow like dash arrows.** `===>`, `<===` and `<===>` join at any length, as the [README](../../../README.md#programming-symbols) promises. Runs of only `=` stay plain after `===`, so you can count them.
- **Other features do not switch the symbols off.** `zero`, `case`, `ss01` and `ss02` are declared after `calt`, because features run in the order of the file. Declared before, they replace the typed characters and `calt` no longer recognizes them: with the other zero, `x<-0` became an arrow.
- **Joined symbols keep their height in capitals.** With `case` on, only the characters left on their own rise.
- **Joined symbols slant in the italic**, unlike `→` or `⌘`, because they sit next to `-`, `=` and `<`, which also slant. The task boxes stay upright.

## See also

[Flows](flows.md) · [Typefaces](../typefaces/README.md)
