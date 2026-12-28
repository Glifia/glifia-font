---
title: npm package
owner: Jesús Omar López González
sources:
  - packages/font/**
verified: 54abec5
status: current
---

# npm package

`@glifia/font` delivers the variable web fonts to web projects. It has two entry points: plain stylesheets for any project and ready-made font objects for Next.js. How to use it is in the [package guide](../../../packages/font/README.md).

## Components

```mermaid
flowchart LR
    webfonts["fonts/*/webfonts/"] --> prepare["prepare.mjs<br/>(prepack)"]
    ofl["OFL.txt"] --> prepare
    prepare --> assets["assets/<br/>WOFF2, WOFF and CSS"]
    prepare --> license["LICENSE.txt"]
    assets --> cssentry["sans.css, mono.css, serif.css"]
    assets --> nextentry["sans, mono, serif<br/>next/font/local"]
    cssentry --> any(["Any web project"])
    nextentry --> next(["Next.js project"])
```

| Component | Responsibility | Code |
|---|---|---|
| Manifest | Name, public entry points and the version of the whole project | `packages/font/package.json` |
| `prepare.mjs` | Fills `assets/` and copies the license before packing | `packages/font/scripts/prepare.mjs` |
| Next.js modules | Call `localFont` with the files, weights, fallbacks and CSS variable of each family | `packages/font/next/` |

## Public entry points

Changing any of these breaks projects that use the package.

| Import | Gives |
|---|---|
| `@glifia/font/sans.css`, `mono.css`, `serif.css` | `@font-face` rules for the family |
| `@glifia/font/sans`, `mono`, `serif` | `GlifiaSans`, `GlifiaMono`, `GlifiaSerif` for Next.js |
| `@glifia/font/assets/*` | The font files, for example to preload one |
| `@glifia/font/package.json` | The manifest |

There is no root import: `import "@glifia/font"` fails, because `exports` has no `"."` entry.

> Inferred: this keeps projects from loading the three families when they need one.

## How it is packed

1. `npm pack` and `npm publish` run `prepack`, which is `node scripts/prepare.mjs`.
2. The script deletes `assets/` and copies the stylesheets and the files they use: the variable fonts, and Regular and Bold in WOFF. The other static weights stay out.
3. It renames `GlifiaSans[wght].woff2` to `GlifiaSans-Variable.woff2`, in the file and in the stylesheet, because some bundlers reject brackets.

It stops with `Missing …: run "uv run scripts/build.py" first` when a family has not been built.

`assets/` and `LICENSE.txt` are not in git. The modules in `next/` point to the renamed files, so renaming a font means changing `prepare.mjs` and those modules together.

## Browser support

The stylesheets serve browsers with and without variable fonts ([ADR 0005](../../adr/0005-support-browsers-without-variable-fonts.md)). Checked on Windows on 2026-12-28 with the packed files, comparing the width of a word in each family and style with the real fonts:

| Browser | Downloads | Result |
|---|---|---|
| Chromium 22 | WOFF | Regular; bold made by the browser |
| Chromium 37, 49 and 61 | WOFF2, WOFF for bold | Regular and Bold |
| Chromium 62 and a current one | WOFF2 | Every weight |
| Firefox 4 | WOFF | Regular; bold made by the browser |
| Firefox 38 | WOFF | Regular and Bold |
| Firefox 39, 52 and 61 | WOFF2, WOFF for bold | Regular and Bold |
| Firefox 62 and a current one | WOFF2 | Every weight |
| Internet Explorer 11 engine | WOFF | Regular; bold made by the browser |
| Current WebKit | WOFF2 | Every weight |

Not checked: old Safari, Edge before Chromium, and phones. Firefox 3.6 did not run the test page, so nothing is known about it. CI does not repeat this check; repeat it when `build.py:stylesheet` changes.

## Next.js details

| Family | Weights | CSS variable | `adjustFontFallback` |
|---|---|---|---|
| Sans | 100 to 900 | `--font-glifia-sans` | Arial |
| Mono | 100 to 900 | `--font-glifia-mono` | off |
| Serif | 300 to 900 | `--font-glifia-serif` | Times New Roman |

`next` is an optional peer dependency, so other projects do not install it.

## Findings

- **No automatic test loads the package.** CI runs `npm pack --dry-run`, which proves the files are there but not that the Next.js modules or the types work.

## Depends on / used by

- Uses: the [font build](../font-build/README.md).
- Used by: the [release workflow](../../architecture/deployment.md) and web projects.
