# @glifia/font

Glifia Sans, Glifia Mono and Glifia Serif as variable web fonts.

```sh
npm install @glifia/font
```

## Any project

Import the stylesheet of the family you need:

```js
import "@glifia/font/sans.css";
import "@glifia/font/mono.css";
```

```css
body { font-family: "Glifia Sans", sans-serif; }
code { font-family: "Glifia Mono", monospace; }
```

| Family | Weights | Italic |
| --- | --- | --- |
| Glifia Sans | 100 to 900 | yes |
| Glifia Mono | 100 to 900 | yes |
| Glifia Serif | 300 to 900 | not yet |

Programming symbols such as `=>` and `!==` join by default in Glifia Mono. Turn them off with `font-variant-ligatures: none`.

## Browsers

| Browser | What it gets |
| --- | --- |
| Chrome 62, Edge 17, Firefox 62, Safari 11 and later | Every weight |
| Older ones with `@supports`, such as Chrome 37 or Firefox 38 | Regular and Bold |
| Internet Explorer 11 and others without `@supports` | Regular, with a bold made by the browser |

Each browser downloads only the files it needs. Next.js includes only the variable fonts.

## Next.js

```jsx
import { GlifiaSans } from "@glifia/font/sans";
import { GlifiaMono } from "@glifia/font/mono";

export default function Layout({ children }) {
  return (
    <html lang="en" className={`${GlifiaSans.className} ${GlifiaMono.variable}`}>
      <body>{children}</body>
    </html>
  );
}
```

Each family also sets a CSS variable: `--font-glifia-sans`, `--font-glifia-mono` and `--font-glifia-serif`.

## License

[SIL Open Font License 1.1](LICENSE.txt). Desktop fonts and sources: [github.com/Glifia/glifia-font](https://github.com/Glifia/glifia-font).
