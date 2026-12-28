---
title: 0003 — One version number for everything
owner: Jesús Omar López González
sources:
  - packages/font/package.json
  - scripts/build.py
  - pyproject.toml
  - .github/workflows/release.yml
verified: 54abec5
status: current
---

# 0003. One version number for everything

- **Status:** accepted
- **Date:** 2026-12-27 (the decision shipped in 0.1.0; this record was written afterwards)
- **Deciders:** Jesús Omar López González
- **Affects:** [font build](../features/font-build/README.md), [npm package](../features/npm-package/README.md), [release](../architecture/deployment.md)

## Context

The fonts, the npm package and the GitHub release each need a version. npm requires three numbers (`0.1.0`); a font stores a major number and three decimals (`0.100`).

## Decision

We will keep the version only in `packages/font/package.json`. The build writes it into the fonts and the release workflow uses it for the tag and the zip names. The three families always share it. The one in `pyproject.toml` is a placeholder (`0`). Only the maintainer decides when it changes.

## Alternatives considered

Alternatives were not recorded at the time.

> Inferred: a version per family would allow a Serif fix without a new Sans, but the package ships the three together. Repeating the number in several files would let them disagree.

## Consequences

- **Good:** one edit changes everything, and `test_fonts.py::test_basics` checks that the fonts carry it.
- **Bad:** every family gets a new version even when only one changed. The font format limits the number to `X.9.99`: after `0.9` comes `1.0`, because `0.10.0` does not build. Written as a font number it would be `0.1000`, the same as `0.100`, which is `0.1.0`.
