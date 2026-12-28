---
title: 0002 — Generate the italics by slanting
owner: Jesús Omar López González
sources:
  - scripts/build.py
verified: 15454b9
status: current
---

# 0002. Generate the italics by slanting

- **Status:** accepted
- **Date:** 2026-12-27 (the decision shipped in 0.1.0; this record was written afterwards)
- **Deciders:** Jesús Omar López González
- **Affects:** [typefaces](../features/typefaces/README.md), [font build](../features/font-build/README.md)

## Context

Sans and Mono need an italic. Each family already has three masters whose points must match, and separate italic drawings would double them for both families.

## Decision

We will not store italic drawings. `build.py:slant` shears the upright masters of Sans and Mono by 9.5 degrees (`ITALIC_ANGLE`). Boxes, arrows and interface symbols keep their outline (`UPRIGHT`). Serif ships without an italic for now.

## Alternatives considered

Alternatives were not recorded at the time.

> Inferred: a drawn italic would allow real cursive shapes, at the cost of six more masters to keep in step. Leaving Serif out suggests that a slanted roman was not considered good enough for a reading face.

## Consequences

- **Good:** a correction to a letter reaches the italic by itself, and the two can never disagree.
- **Bad:** the italic cannot have its own shapes, and round strokes are not corrected after the shear. A letter cannot be adjusted only in italic without changing the build.
