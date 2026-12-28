---
title: Feature — programming symbols flows
owner: Jesús Omar López González
sources:
  - sources/GlifiaMono/**/features.fea
verified: 54abec5
status: current
---

# Flows

## Shaping `<->`

```mermaid
sequenceDiagram
    autonumber
    actor U as Writer
    participant S as Text shaper
    participant C as calt lookups
    U->>S: "<->"
    S->>C: less, hyphen, greater
    C->>C: shaft_right: hyphen before greater becomes dash.mid
    C->>C: arrow_left: less before dash.mid becomes arrow.left
    C->>C: arrow_right: greater after dash.mid becomes arrow.right
    C-->>S: arrow.left, dash.mid, arrow.right
    S-->>U: one arrow across three cells
```

Source: the lookups named above in `sources/GlifiaMono/GlifiaMono-Regular.ufo/features.fea`; the result is pinned by `test_joins` in `tests/test_code_symbols.py`.

For `->`, `shaft_right` and `arrow_right` apply the same way, then `shaft_start` turns the first `dash.mid` into `dash.start`. With `calt` off, none of this runs.

See [the lookup table](README.md#lookup-structure).
