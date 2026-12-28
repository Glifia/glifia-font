<picture>
  <source media="(prefers-color-scheme: dark)" srcset="documentation/specimen-dark.svg">
  <img alt="Glifia Sans, Glifia Mono and Glifia Serif, with sample text and nine weights" src="documentation/specimen-light.svg">
</picture>

# Glifia

A type family for interfaces, code and reading: Sans, Mono and Serif. The three share their heights, so you can mix them on one line without resizing.

[Español](README.es.md)

> Version 0.1.0 is the first one. Drawings and spacing may still change between versions.

| Family | Weights | Italic |
| --- | --- | --- |
| Glifia Sans | 100 to 900 | slanted |
| Glifia Mono | 100 to 900 | slanted |
| Glifia Serif | 300 to 900 | not yet |

Each family comes as one variable font and as separate weights. It covers the Latin languages of Europe and the Americas, with fractions, arrows, maths, currency and interface symbols.

## Install

**Desktop**: download a `.zip` from [Releases](https://github.com/Glifia/glifia-font/releases) and install the files in `variable/`. If your program does not support variable fonts, install the ones in `ttf/` instead, not both.

**Web**: install the npm package and import a stylesheet. The [package guide](packages/font/README.md) also covers Next.js.

```sh
npm install @glifia/font
```

```js
import "@glifia/font/sans.css";
```

## Programming symbols

Glifia Mono joins the symbols you type in pairs, and you can still count them: `==` and `===` look different at a glance, because one line stays open between characters.

- **Joined**: `->` `=>` `<=>` `==` `!==` `<=` `>=` `|>` `<>` `##` `++` `|->` and arrows of any length.
- **Brought together**: `::` `&&` `??=` `...` `..=` `?.` `</>` `/*` `{{` and about a hundred more.
- **Drawn for you**: `- [x]` becomes a ticked box, `|---|---|` a table line, and the `:` of `10:30` and the `x` of `1920x1080` line up with the figures.

Every character keeps its own width, so the cursor, the selection and the colours work as usual. The symbols are on by default, but most editors ask you to enable ligatures:

| Editor | Setting |
| --- | --- |
| VS Code | `"editor.fontFamily": "Glifia Mono"`, `"editor.fontLigatures": true` |
| VS Code terminal | `"terminal.integrated.fontFamily": "Glifia Mono"`, `"terminal.integrated.fontLigatures.enabled": true` |
| JetBrains IDEs | Settings › Editor › Font: choose Glifia Mono and tick *Enable ligatures* |
| Any website | On by default; turn them off with `font-variant-ligatures: none` |

## Alternates

| Feature | Effect | Families |
| --- | --- | --- |
| `zero` | The other zero: slashed in Sans and Serif, plain in Mono | all |
| `ss01` | Straight l in Sans, slab l in Mono | Sans, Mono |
| `ss02` | Single-storey a | Sans, Mono |
| `liga` | Joined fi and fl, on by default | Serif |
| `tnum` | Figures of equal width | Sans, Serif |
| `case` | Punctuation aligned with capitals | all |
| `frac`, `sups`, `subs`, `ordn` | Fractions, superiors, inferiors and ordinals | all |

## Build

You need [uv](https://docs.astral.sh/uv/). It installs the right Python and tools by itself.

```sh
uv run scripts/build.py     # about three minutes; the fonts appear in fonts/
uv run pytest
```

[CONTRIBUTING.md](CONTRIBUTING.md) explains how to change a letter and how to publish a version.

## How it was made

Glifia was drawn with Python programs that described each letter by its strokes and weights. Part of that code was written with the help of AI, under the direction and review of the author. The outlines are original and were not taken from other fonts. The editable files in `sources/` are now the only original: letters are changed there by hand.

## License

[SIL Open Font License 1.1](OFL.txt). You can use Glifia in any project, also commercial ones, and modify it. You cannot sell the fonts on their own.

Copyright 2026 Jesús Omar López González.
