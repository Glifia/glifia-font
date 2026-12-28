---
title: Glossary
owner: Jesús Omar López González
sources:
  - scripts/**
  - sources/*/*.designspace
verified: 54abec5
status: current
---

# Glossary

Terms as this project uses them.

## Sources

| Term | Meaning | Not to be confused with | In the repository |
|---|---|---|---|
| UFO | Folder format that holds the editable source of one master | A built font (TTF, WOFF2) | `sources/**/*.ufo` |
| Designspace | File that lists the weight axis, masters and instances of a family | A UFO: it holds no drawings | `sources/*/*.designspace` |
| Master | A drawing of the whole family at one weight, edited by hand | An instance | `GlifiaSans-Thin.ufo` |
| Instance | A named weight calculated from the masters, such as SemiBold | A master | `<instance>` in the designspace |
| Glyph | One drawable shape. It may have no character of its own | A character, which is what you type | `*.glif` |
| Contour | A closed outline inside a glyph | A component | `<contour>` in a `.glif` |
| Component | A glyph reused inside another: `á` is `a` plus an accent | A contour | `<component>` in a `.glif` |
| Anchor | A named point where an accent attaches | A point of the outline | `<anchor>` in a `.glif` |
| Font unit | The unit of every measure. The em, the size of the drawing grid, is 2000 units | Pixels | `unitsPerEm` |
| Advance width | Horizontal space a glyph takes. In Mono, 1200 units | The width of its ink | `<advance>` in a `.glif` |

## Behavior with text

| Term | Meaning | Not to be confused with | In the repository |
|---|---|---|---|
| Shaping | Turning typed characters into placed glyphs. The app that shows the text does it | Drawing the glyphs | `tests/helpers.py:shape` |
| Feature | A named group of rules that replace or move glyphs and that can be switched | A feature of this documentation | `features.fea` |
| Lookup | One step of rules inside a feature. They run in order | A feature | `lookup` in `features.fea` |
| `calt` | *Contextual alternates*, on by default. In Mono it drives the programming symbols | `liga`, the `fi` and `fl` of Serif | `features.fea` of Mono |
| Joined symbol | Characters whose pieces connect, such as `==` | A gathered symbol | `JOINED` in `tests/test_code_symbols.py` |
| Gathered symbol | Characters only moved closer, such as `::` | A joined symbol | `GATHERED` in `tests/test_code_symbols.py` |

## Build and release

| Term | Meaning | Not to be confused with | In the repository |
|---|---|---|---|
| Variable font | One file with every weight in a range | A static font, with one weight | `fonts/*/variable/` |
| Italic | The upright slanted 9.5 degrees by the build | A separately drawn italic | `build.py:slant` |
| Proof | Page that compares two builds, glyph by glyph | The specimen | `scripts/proof.py` |
| Specimen | The images of the main README | The proof | `scripts/specimen.py` |
| Staged package | A version sent to npm that waits for approval | A published version | `npm stage publish` in `release.yml` |
