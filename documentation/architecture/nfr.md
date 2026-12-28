---
title: Non-functional requirements
owner: Jesús Omar López González
sources:
  - tests/**
  - scripts/build.py
  - pyproject.toml
  - .github/workflows/build.yml
verified: 54abec5
status: current
---

# Non-functional requirements

Only limits that the code or CI enforces are listed as targets. Units are font units: the em is 2000.

## Drawing quality

| Requirement | Target | Checked by |
|---|---|---|
| The three families share their heights | x-height 1100, capitals 1400, ascender 1490, descender -400 | `test_sources.py::test_families_share_their_heights` |
| Same line spacing in every font | 1920 above, 480 below, no gap | `test_fonts.py::test_basics` |
| Every Mono glyph has one width | 1200, or 0 for glyphs that take no space | `test_fonts.py::test_mono_has_one_width` |
| Letters gain weight evenly | Ink halfway between two masters within 7% of their average | `test_fonts.py::test_letters_gain_weight_evenly` |
| Characters do not touch | At least 4 units apart, at the default weight, 700 and 900 | `test_text.py::test_characters_do_not_touch` |
| Programming symbols do not touch | At least 4 units apart, at 100, 400 and 900 | `test_code_symbols.py::test_gathered_symbols_do_not_touch` |
| Language coverage | The `GF_Latin_Core` character set, plus ₡ ₲ ₿ № | `test_fonts.py::test_covers_the_latin_languages` |

## Build and compatibility

| Requirement | Target | Enforced by |
|---|---|---|
| Same sources, same files | Fixed build date | `SOURCE_DATE_EPOCH` in `scripts/build.py` |
| Same tools everywhere | Python 3.13 and locked packages | `pyproject.toml`, `uv.lock`, `--locked` in CI |
| Version fits in a font | At most `X.9.99` | `build.py:font_version` |
| Next.js | 13.2.0 or later | `peerDependencies` in `packages/font/package.json` |
| Time in CI | At most 30 minutes to build and check | `timeout-minutes` in `build.yml` |

Availability, latency, data retention and backups do not apply: there is no service and no stored data.

## Recommended, not enforced

| Area | Recommendation | Today |
|---|---|---|
| Size of a web font | Up to 75 kB per variable WOFF2, and 40 kB per WOFF. There is no maximum: above that, look for the cause before publishing | 55 to 60 kB, and 28 to 36 kB |
| Browsers | As old as possible, with at least a readable Regular | [Checked browsers](../features/npm-package/README.md#browser-support) |
| Operating systems | As old as possible. The static fonts in `ttf/` are for systems and programs without variable fonts | Not checked on old systems |

The 75 and 40 kB leave room to grow over today's sizes without letting a mistake double them. Sizes are measured in `fonts/*/webfonts/` after a full build.
