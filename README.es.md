<picture>
  <source media="(prefers-color-scheme: dark)" srcset="documentation/specimen-dark.svg">
  <img alt="Glifia Sans, Glifia Mono y Glifia Serif, con texto de muestra y nueve pesos" src="documentation/specimen-light.svg">
</picture>

# Glifia

Una familia tipográfica para interfaces, código y lectura: Sans, Mono y Serif. Las tres comparten alturas, así que puedes mezclarlas en una misma línea sin cambiar tamaños.

[English](README.md)

> La versión 0.1.0 es la primera. Los dibujos y los espacios todavía pueden cambiar entre versiones.

| Familia | Pesos | Itálica |
| --- | --- | --- |
| Glifia Sans | 100 a 900 | inclinada |
| Glifia Mono | 100 a 900 | inclinada |
| Glifia Serif | 300 a 900 | todavía no |

Cada familia viene como una sola fuente variable y también en pesos separados. Cubre los idiomas latinos de Europa y América, con fracciones, flechas, matemáticas, monedas y símbolos de interfaz.

## Instalación

**En tu equipo**: descarga un `.zip` de [Releases](https://github.com/Glifia/glifia-font/releases) e instala los archivos de `variable/`. Si tu programa no admite fuentes variables, instala los de `ttf/`, pero no ambos.

**En la web**: instala el paquete de npm e importa una hoja de estilos. La [guía del paquete](packages/font/README.md), en inglés, también explica Next.js.

```sh
npm install @glifia/font
```

```js
import "@glifia/font/sans.css";
```

## Símbolos de programación

Glifia Mono une los símbolos que se escriben juntos, y aun así puedes contarlos: `==` y `===` se distinguen de un vistazo, porque una de sus líneas queda abierta entre caracteres.

- **Se unen**: `->` `=>` `<=>` `==` `!==` `<=` `>=` `|>` `<>` `##` `++` `|->` y flechas de cualquier largo.
- **Se acercan**: `::` `&&` `??=` `...` `..=` `?.` `</>` `/*` `{{` y cerca de cien más.
- **Se dibujan solos**: `- [x]` se vuelve una casilla marcada, `|---|---|` la línea de una tabla, y los `:` de `10:30` y la `x` de `1920x1080` se alinean con los números.

Cada carácter conserva su ancho, así que el cursor, la selección y los colores funcionan como siempre. Vienen activados, pero casi todos los editores piden habilitar las ligaduras:

| Editor | Ajuste |
| --- | --- |
| VS Code | `"editor.fontFamily": "Glifia Mono"`, `"editor.fontLigatures": true` |
| Terminal de VS Code | `"terminal.integrated.fontFamily": "Glifia Mono"`, `"terminal.integrated.fontLigatures.enabled": true` |
| IDE de JetBrains | Settings › Editor › Font: elige Glifia Mono y marca *Enable ligatures* |
| Cualquier sitio web | Activados; se apagan con `font-variant-ligatures: none` |

## Alternativas

| Función | Efecto | Familias |
| --- | --- | --- |
| `zero` | El otro cero: con barra en Sans y Serif, liso en Mono | todas |
| `ss01` | l recta en Sans, l con remates en Mono | Sans, Mono |
| `ss02` | a de un solo piso | Sans, Mono |
| `liga` | fi y fl unidas, activadas por defecto | Serif |
| `tnum` | Números del mismo ancho | Sans, Serif |
| `case` | Puntuación alineada con las mayúsculas | todas |
| `frac`, `sups`, `subs`, `ordn` | Fracciones, superíndices, subíndices y ordinales | todas |

## Compilar

Necesitas [uv](https://docs.astral.sh/uv/). Instala por su cuenta el Python y las herramientas correctas.

```sh
uv run scripts/build.py     # unos tres minutos; las fuentes quedan en fonts/
uv run pytest
```

[CONTRIBUTING.md](CONTRIBUTING.md), en inglés, explica cómo cambiar una letra y cómo publicar una versión.

## Cómo se hizo

Glifia se dibujó con programas de Python que describían cada letra por sus trazos y grosores. Parte de ese código se escribió con ayuda de IA, bajo la dirección y revisión del autor. Los trazos son originales y no se tomaron de otras fuentes. Ahora los archivos editables de `sources/` son el único original: las letras se cambian ahí, a mano.

## Licencia

[SIL Open Font License 1.1](OFL.txt). Puedes usar Glifia en cualquier proyecto, también comercial, y modificarla. No puedes vender las fuentes por sí solas.

Copyright 2026 Jesús Omar López González.
