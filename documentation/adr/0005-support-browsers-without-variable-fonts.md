---
title: 0005 — Support browsers without variable fonts
owner: Jesús Omar López González
sources:
  - scripts/build.py
  - packages/font/scripts/prepare.mjs
verified: 54abec5
status: current
---

# 0005. Support browsers without variable fonts

- **Status:** accepted
- **Date:** 2026-12-28
- **Deciders:** Jesús Omar López González
- **Affects:** [font build](../features/font-build/README.md), [npm package](../features/npm-package/README.md)

## Context

The author wants the web fonts to work in browsers as old as possible. The stylesheets offered one variable WOFF2 file per style. Browsers without WOFF2 got no Glifia at all, and those with WOFF2 but without variable fonts got only Regular.

## Decision

We will keep the variable WOFF2 as the first choice and add Regular and Bold in WOFF, upright and italic. Regular is the second source of the main rule. Bold goes inside `@supports not (font-variation-settings: normal)`, so browsers with variable fonts never see it.

## Alternatives considered

| Option | Why not |
|---|---|
| Every static weight for old browsers | Nine weights per style for browsers that few people use. Regular and Bold cover normal text |
| TTF or EOT as well | They would add only browsers from 2013 or earlier, such as Android before 4.4 and Internet Explorer 8, for ten or more files |

## Consequences

- **Good:** text is in Glifia from Chromium 22, Firefox 4 and Internet Explorer 11, the oldest ones [checked](../features/npm-package/README.md#browser-support). Browsers with variable fonts download the same as before.
- **Bad:** the package grows by ten files, about 320 kB, although no visitor downloads them all. Browsers without `@supports` still draw their own bold.
