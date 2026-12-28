---
title: Feature — typefaces
owner: Jesús Omar López González
sources:
  - sources/**
  - tests/**
verified: 15454b9
status: current
---

# Typefaces

Three families for interfaces, code and reading. What they are for and how to install them is in the [README](../../../README.md); weights per family and the steps to change a letter are in [CONTRIBUTING](../../../CONTRIBUTING.md#change-a-letter). Terms: [glossary](../../glossary.md).

| Family | What sets it apart | Weight axis | Named instances | Italic |
| --- | --- | --- | --- | --- |
| Glifia Sans | proportional, has `tnum` | 100–900 | 9 | generated |
| Glifia Mono | every glyph 1200 units wide or 0, has [programming symbols](../programming-symbols/README.md) | 100–900 | 9 | generated |
| Glifia Serif | proportional, has `tnum` and `liga` (`fi`, `fl`) | 300–900 | 7 | none |

Source: `sources/Glifia*/*.designspace`, each Regular `features.fea`, `tests/test_sources.py::test_mono_masters_have_one_width`, `WITH_ITALIC` in `scripts/build.py`. Italics have no source files ([ADR 0002](../../adr/0002-generate-italics-by-slanting.md), [font build](../font-build/README.md)).

## Sources layout

Each family is `sources/Glifia<Family>/` with one `.designspace` and three master UFOs ([ADR 0001](../../adr/0001-ufo-sources-are-the-only-original.md)). Fields are described in [data](data.md).

| File in a UFO | Holds |
| --- | --- |
| `glyphs/*.glif`, `glyphs/contents.plist` | one glyph per file, and the name-to-file map |
| `features.fea` | OpenType features; the same text in the three masters |
| `fontinfo.plist` | names, metrics, version |
| `lib.plist` | `public.glyphOrder`, `public.openTypeCategories`, `public.skipExportGlyphs` |
| `kerning.plist`, `groups.plist` | kerning (Sans and Serif; Mono has none) |

## Components

```mermaid
flowchart TB
    ds["Family .designspace"] --> light["Lightest master UFO"]
    ds --> regular["Regular master UFO"]
    ds --> black["Black master UFO"]
    light --> build["scripts/build.py"]
    regular --> build
    black --> build
    build --> fonts["fonts/ output"]
    fonts --> tests["tests/"]
    ds --> tests
```

| Component | Responsibility | Code |
| --- | --- | --- |
| Designspace | weight axis, masters, named instances | `sources/Glifia*/*.designspace` |
| Masters | drawings, metrics, features | `sources/Glifia*/*.ufo` |
| Build | compiles the fonts, see [font build](../font-build/README.md) | `scripts/build.py` |
| Tests | check sources and built fonts | `tests/` |

## Coverage

Counted by loading each Regular master with `ufoLib2` (the three masters have the same count).

| Family | Glyphs | Glyphs with a code point | Code points | Outline glyphs | Component glyphs | Empty glyphs |
| --- | --- | --- | --- | --- | --- | --- |
| Sans | 507 | 443 | 448 | 230 | 276 | 1 (`space`) |
| Mono | 562 | 457 | 462 | 305 | 255 | 2 (`space`, `blank`) |
| Serif | 507 | 445 | 450 | 228 | 278 | 1 (`space`) |

Every variable font must cover `GF_Latin_Core` (except U+00AD) and `₡ ₲ ₿ №` (`tests/test_fonts.py::test_covers_the_latin_languages`). A full build has 5 variable and 43 static fonts (`test_every_font_was_built`).

## OpenType features

From each Regular `features.fea`. What the alternates look like is in the [README](../../../README.md#alternates).

| Feature | Sans | Mono | Serif | Note |
| --- | --- | --- | --- | --- |
| `ccmp` | yes | yes | yes | lookup `dotless`: `i` and `j` lose the dot before an accent |
| `locl` | yes | yes | yes | Romanian and Moldovan comma-below letters |
| `sups`, `subs`, `sinf`, `numr`, `dnom` | yes | yes | yes | small figures |
| `frac` | yes | yes | yes | lookups `numerators`, `denominators` |
| `ordn`, `zero`, `case` | yes | yes | yes | |
| `tnum`, `pnum` | yes | no | yes | Mono figures already share one width |
| `liga` | no | no | yes | `fi`, `fl` |
| `ss01` | straight l | slab l | no | stylistic set |
| `ss02` | single-storey a | single-storey a | no | stylistic set |
| `calt` | no | yes | no | [programming symbols](../programming-symbols/README.md) |

Sans and Serif differ only in `liga` (Serif only) and `ss01`/`ss02` (Sans only). Mono differs from Sans by having no `tnum`/`pnum`, another `ss01` name and `calt`.

No `features.fea` declares mark positioning or kerning. The compiler generates them from the glyph anchors (`mark`, `mkmk`) and from `kerning.plist` (`kern`).

## Depends on / used by

- Uses: fontTools designspace and `ufoLib2` to read the sources (`tests/test_sources.py`).
- Used by: `scripts/build.py` ([font build](../font-build/README.md)) and the tests.

## Findings

- [README](../../../README.md#alternates) lists no `liga`, although Serif has `fi` and `fl` (`sources/GlifiaSerif/GlifiaSerif-Regular.ufo/features.fea`).
- `slant` in `scripts/build.py` keeps a glyph upright only if its first code point is in `UPRIGHT`. Glyphs without a code point are slanted, such as `arrowleft.case` and Mono's `task.open` and `task.done`. README and CONTRIBUTING say arrows and interface symbols stay upright. Measured in the built `GlifiaMono-Italic[wght].ttf`: the left side of `task.open` leans from -162 to 52 units; in the upright font it stays at -64.

## Open questions

- TBD (owner: Jesús Omar López González): should the variants without a code point (`arrowleft.case`, `task.open`, `task.done`) stay upright in italics?

## See also

[Data](data.md) · [Programming symbols](../programming-symbols/README.md)
