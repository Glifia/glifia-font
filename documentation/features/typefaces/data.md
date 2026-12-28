---
title: Feature — typefaces data model
owner: Jesús Omar López González
sources:
  - sources/**
  - tests/test_sources.py
  - tests/test_fonts.py
verified: 15454b9
status: current
---

# Data model

The entities stored under `sources/`. Terms: [glossary](../../glossary.md).

```mermaid
erDiagram
    DESIGNSPACE ||--|{ MASTER : lists
    DESIGNSPACE ||--|{ INSTANCE : names
    MASTER ||--|{ GLYPH : contains
    GLYPH ||--o{ CONTOUR : draws
    GLYPH ||--o{ COMPONENT : reuses
    GLYPH ||--o{ ANCHOR : has
    COMPONENT }o--|| GLYPH : "points to"
```

## Data dictionary

Lengths are in font units, 2000 per em. y is 0 on the baseline.

| Entity.field | Type | Meaning | Valid values | Units | Written in |
| --- | --- | --- | --- | --- | --- |
| designspace.axis | axis | weight axis `wght` | 100–900 (Serif 300–900), default 400 | weight value | `.designspace` |
| designspace.`public.skipExportGlyphs` | list | glyphs used as parts but not exported | `caroncomb.alt` | — | `.designspace` |
| master.stylename, location | string, number | where the master sits on the axis | Thin 100 or Light 300, Regular 400, Black 900 | weight value | `.designspace` |
| master.unitsPerEm | integer | size of the em | 2000 | units | `fontinfo.plist` |
| master.xHeight, capHeight | integer | heights of lowercase and capitals | 1100, 1400 | units | `fontinfo.plist` |
| master.ascender, descender | integer | design limits | 1490, -400 | units | `fontinfo.plist` |
| master.versionMajor, versionMinor | integer | replaced by the build from `packages/font/package.json` | see `font_version` in `scripts/build.py` | — | `fontinfo.plist` |
| instance.stylename, location | string, number | a named static weight | one per 100 on the axis | weight value | `.designspace` |
| instance.stylemapfamilyname, stylemapstylename | string | family and style grouping | style `regular` or `bold` | — | `.designspace` |
| glyph.name | string | identifier; suffixes mark variants (`.case`, `.tf`, `.start`) | unique in a master | — | `.glif` |
| glyph.advance width | integer | horizontal space the glyph takes | Mono: 0 or 1200 | units | `.glif` |
| glyph.unicode | hex, zero or more | code points that type the glyph | may be none | — | `.glif` |
| contour.point | x, y, type, smooth | closed outline | type `line`, `curve` or none (off-curve control) | units | `.glif` |
| component.base | glyph name | glyph drawn inside this one | a glyph of the same master | — | `.glif` |
| component.xOffset, yOffset | number | where the part is placed; no source component is scaled or rotated | default 0 | units | `.glif` |
| anchor.name, x, y | string, numbers | attachment point | `top`, `bottom`, `ogonek` on letters and marks; `_top`, `_bottom` on combining marks | units | `.glif` |

Three kinds of glyph exist in the sources:

- Outline: has contours, such as `A`.
- Component: built from other glyphs; `aacute` is `a` plus `acutecomb`, and `lcaron` uses `caroncomb.alt`.
- Empty: `space`, and `blank` in Mono, used by [programming symbols](../programming-symbols/README.md).

No glyph mixes contours and components. Ligature parts such as `equal.start` are ordinary outline glyphs, one cell each.

## Invariants the tests enforce

| Invariant | Test |
| --- | --- |
| The masters of a family have the same glyph names | `tests/test_sources.py::test_masters_match` |
| Each glyph has the same contour point types in order, component bases in order, anchor names and code points in all masters | `tests/test_sources.py::test_masters_match` |
| All masters: unitsPerEm 2000, xHeight 1100, capHeight 1400, ascender 1490, descender -400 | `tests/test_sources.py::test_families_share_their_heights` |
| Mono glyph widths are only 0 or 1200 | `tests/test_sources.py::test_mono_masters_have_one_width` |
| The masters of a family have the same feature text | `tests/test_sources.py::test_masters_share_their_features` |
| Weight axis range and default, and one instance per 100 | `tests/test_fonts.py::test_weight_axis` |
| Halfway between masters, a letter or figure has about the average ink (within 7 %) | `tests/test_fonts.py::test_letters_gain_weight_evenly` |
| Line metrics of built fonts: 1920, -480, 0 | `tests/test_fonts.py::test_basics` |
| Tested character pairs keep at least 4 units between their ink | `tests/test_text.py::test_characters_do_not_touch` |
| A typed accent sits over the letter, and `i` loses its dot | `tests/test_text.py::test_typed_accents_sit_over_the_letter` |

## Retention

The data is versioned in Git. There is no personal data in these entities.
