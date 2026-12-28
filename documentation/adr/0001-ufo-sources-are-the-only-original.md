---
title: 0001 — UFO sources are the only original
owner: Jesús Omar López González
sources:
  - scripts/build.py
  - .gitignore
verified: 15454b9
status: current
---

# 0001. UFO sources are the only original

- **Status:** accepted
- **Date:** 2026-12-27 (the decision shipped in 0.1.0; this record was written afterwards)
- **Deciders:** Jesús Omar López González
- **Affects:** [typefaces](../features/typefaces/README.md), [font build](../features/font-build/README.md)

## Context

Glifia was first drawn with Python programs that described each letter by its strokes and weights ([README.md](../../README.md#how-it-was-made)). From then on there could be two originals, the programs and the drawings they produced, and one built copy of the fonts.

## Decision

We will keep one original: the UFO masters and designspace files in `sources/`. Letters are changed there by hand. The drawing programs are not part of the repository, and built fonts are not committed (`/fonts/` in `.gitignore`).

## Alternatives considered

Alternatives were not recorded at the time.

> Inferred: keeping the drawing programs as the original would have forced every contributor to change Python to move a curve. Keeping both would have let them disagree. Committing the fonts would have added binary files that cannot be reviewed and may not match the sources.

## Consequences

- **Good:** any UFO editor can open the sources, and a change is a readable text difference.
- **Bad:** a letter that needs a systematic change must be edited in every master, and nobody can install the fonts from a clone without building them.
