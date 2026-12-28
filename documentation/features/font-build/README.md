---
title: Font build
owner: Jesús Omar López González
sources:
  - scripts/**
  - pyproject.toml
  - tests/test_fonts.py
verified: 15454b9
status: current
---

# Font build

Turns the drawings in `sources/` into every font Glifia ships, and gives two ways to look at the result: a before-and-after page and the README images. The commands are in [CONTRIBUTING.md](../../../CONTRIBUTING.md#set-up).

## Components

```mermaid
flowchart TB
    masters["UFO masters<br/>and designspace"] --> prepare["prepare<br/>version, names, slant"]
    pkg["package.json version"] --> prepare
    prepare --> fontmake["fontmake"]
    fontmake --> finish["finish<br/>rendering tables, STAT, names"]
    finish --> ttf["variable/ and ttf/"]
    finish --> toweb["to_web"]
    toweb --> webfonts["webfonts/*.woff2"]
    webfonts --> css["stylesheet<br/>glifia-family.css"]
    ttf --> proof["proof.py<br/>out/proof.html"]
    ttf --> specimen["specimen.py<br/>README images"]
```

| Component | What it does | Code |
|---|---|---|
| `font_version` | Turns `0.1.0` into the font version `0.100` | `scripts/build.py` |
| `prepare` | Copies a family to a temporary folder, so `sources/` is never modified, and slants it if asked | `scripts/build.py` |
| `slant` | Shears a master 9.5 degrees around the middle of the x-height. Characters in `UPRIGHT` keep their outline | `scripts/build.py` |
| `fontmake` | Runs the fontmake compiler and stops the build if it fails | `scripts/build.py` |
| `finish` | Sets smooth rendering at every size (`gasp`, `prep`), weight and italic names (`STAT`) and the name prefix of variable fonts | `scripts/build.py` |
| `to_web`, `stylesheet` | Write the WOFF2 files and the `@font-face` rules of the variable ones | `scripts/build.py` |
| `proof.py` | Shows each glyph whose outline or width changed | `scripts/proof.py` |
| `specimen.py` | Draws `specimen-light.svg` and `specimen-dark.svg` | `scripts/specimen.py` |

## What a full build produces

| Folder in `fonts/Glifia<Family>/` | Contents | Total for the three families |
|---|---|---|
| `variable/` | One TTF per style | 5: Sans and Mono with italic, Serif without |
| `ttf/` | One TTF per weight and style | 43 |
| `webfonts/` | The same fonts as WOFF2, plus one stylesheet | 48 fonts, 3 stylesheets |

`test_fonts.py::test_every_font_was_built` checks the 5 and 43; `test_web_files` checks that each has its WOFF2.

## Good to know

- Building a family **deletes its folder first** (`build`). After `--variable-only`, its static fonts are gone and the tests fail until you run a full build.
- Italics exist only in the build: [ADR 0002](../../adr/0002-generate-italics-by-slanting.md).
- A fixed `SOURCE_DATE_EPOCH` makes the same sources produce the same files.
- The proof compares variable fonts at Regular and at the lightest and heaviest weights.

## Errors

| Message | Cause | What to do |
|---|---|---|
| `Version X does not fit in a font: the limits are X.9.99` | Minor above 9 or patch above 99 | Choose another version: [ADR 0003](../../adr/0003-one-version-number.md) |
| `unknown family: …` | A name other than `Sans`, `Mono` or `Serif` | Use one of the three, without "Glifia" |
| Output of fontmake | The compiler rejected a source | Often masters that no longer match. `uv run pytest tests/test_sources.py` names the glyph and needs no build |
| `no variable fonts in …` | `proof.py` found nothing to compare | Build first |
| `'…' does not fit` | A line of the specimen is wider than the image | Shorten it or reduce its size in `LINES` |

## Findings

- **Some interface symbols are slanted in the italics.** `slant` recognizes upright symbols by their character, so variants without one are slanted: see [typefaces](../typefaces/README.md#findings).
- **The proof does not list removed glyphs.** `proof.py:changes` goes through the glyphs of the new font only.
- **The proof does not list spacing or feature changes.** It compares outlines and widths, so new kerning or a different `calt` rule shows only if it happens to affect the sample line.

## Depends on / used by

- Uses: [typefaces](../typefaces/README.md) and the version in `packages/font/package.json`.
- Used by: the [npm package](../npm-package/README.md), the tests and [both workflows](../../architecture/deployment.md).
