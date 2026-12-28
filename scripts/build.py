"""Compile the fonts in sources/ into fonts/ (variable, static and web files).

    uv run scripts/build.py                        # everything
    uv run scripts/build.py Sans                   # one family
    uv run scripts/build.py Mono --variable-only   # quick check of a change
"""
import argparse
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import ufoLib2
from fontTools.designspaceLib import DesignSpaceDocument
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ("Sans", "Mono", "Serif")
WITH_ITALIC = ("Sans", "Mono")
WEIGHTS = {100: "Thin", 200: "ExtraLight", 300: "Light", 400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold", 900: "Black"}
ITALIC_ANGLE = 9.5
# Boxes, arrows and interface symbols stay upright in the italics.
UPRIGHT = set("─│┌┐└┘├┤┬┴┼█▀▄▌▐■□●○▲▼▶◀⌘⌥⇧⏎⌃✕✓←→↑↓↔↕↗↘↙↖©®")
UPRIGHT_PARTS = {"task.open", "task.done"}      # drawn by the programming symbols, without a character
# Weights that the stylesheets give to browsers without variable fonts, upright and italic.
OLD_BROWSERS = (("Regular", "Bold"), ("Italic", "BoldItalic"))
# Fixed date, so the same sources always produce the same files.
os.environ.setdefault("SOURCE_DATE_EPOCH", "1798416000")


def font_version():
    """Version of the npm package as OpenType numbers: 0.1.0 is 0.100, 1.2.3 is 1.203."""
    text = json.loads((ROOT / "packages/font/package.json").read_text(encoding="utf-8"))["version"]
    major, minor, patch = map(int, text.split("."))
    if minor > 9 or patch > 99:
        sys.exit(f"Version {text} does not fit in a font: the limits are X.9.99")
    return major, minor * 100 + patch


def slant(font):
    """Shear a master around the middle of the x-height."""
    slope = math.tan(math.radians(ITALIC_ANGLE)); middle = font.info.xHeight / 2
    font.info.italicAngle = -ITALIC_ANGLE
    upright = {glyph.name for glyph in font if glyph.unicodes and chr(glyph.unicodes[0]) in UPRIGHT} | UPRIGHT_PARTS
    for glyph in font:
        if glyph.name in upright or any(part.baseGlyph in upright for part in glyph.components):
            continue
        for contour in glyph:
            for point in contour:
                point.x = round(point.x + slope * (point.y - middle))
        for anchor in glyph.anchors:
            anchor.x = round(anchor.x + slope * (anchor.y - middle))
        for component in glyph.components:
            xx, xy, yx, yy, dx, dy = component.transformation
            component.transformation = (xx, xy, yx, yy, round(dx + slope * dy), dy)


def italic_name(style):
    return "Italic" if style == "Regular" else f"{style} Italic"


def prepare(family, italic, folder):
    """Copy a family to a work folder with its version and, if asked, slanted."""
    source = ROOT / "sources" / f"Glifia{family}"
    space = DesignSpaceDocument.fromfile(source / f"Glifia{family}.designspace")
    for master in space.sources:
        font = ufoLib2.Font.open(source / master.filename)
        font.info.versionMajor, font.info.versionMinor = font_version()
        if italic:
            slant(font); font.info.styleName = master.styleName = italic_name(master.styleName)
        font.save(folder / master.filename); master.path = str(folder / master.filename)
    for instance in space.instances:
        if italic:
            instance.styleName = italic_name(instance.styleName)
            instance.styleMapStyleName = {"regular": "italic", "bold": "bold italic"}[instance.styleMapStyleName]
            instance.name = instance.postScriptFontName = f"Glifia{family}-{instance.styleName.replace(' ', '')}"
        instance.path = str(folder / "instances" / f"{instance.name}.ufo")
    path = folder / f"Glifia{family}{'-Italic' if italic else ''}.designspace"
    space.write(path)
    return path


def fontmake(designspace, *arguments):
    command = [sys.executable, "-m", "fontmake", "-m", str(designspace), "--verbose", "WARNING", *map(str, arguments)]
    result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.returncode:
        sys.exit(result.stdout[-3000:] + result.stderr[-3000:])


def finish(path, italic):
    """Smooth rendering at every size, weight and italic names (STAT), and the variable font prefix."""
    font = TTFont(path)
    gasp = font["gasp"] = newTable("gasp"); gasp.version = 1; gasp.gaspRange = {0xFFFF: 15}
    prep = font["prep"] = newTable("prep"); prep.program = ttProgram.Program()
    prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"]); font["head"].flags |= 1 << 3
    if "fvar" in font:
        axis, = font["fvar"].axes; weights = [w for w in WEIGHTS if axis.minValue <= w <= axis.maxValue]
        prefix = font["name"].getBestFamilyName().replace(" ", "") + ("Italic" if italic else "Roman")
        font["name"].setName(prefix, 25, 3, 1, 0x409)
    else:
        weights = [font["OS/2"].usWeightClass]
    values = [dict(value=w, name=WEIGHTS[w], flags=2, linkedValue=700) if w == 400 else dict(value=w, name=WEIGHTS[w]) for w in weights]
    slope = dict(value=1, name="Italic") if italic else dict(value=0, name="Roman", flags=2, linkedValue=1)
    buildStatTable(font, [dict(tag="wght", name="Weight", ordering=0, values=values), dict(tag="ital", name="Italic", ordering=1, values=[slope])], macNames=False)
    font.save(path)


def to_web(path, folder, flavor="woff2"):
    font = TTFont(path); font.flavor = flavor; font.save(folder / path.with_suffix(f".{flavor}").name)


def stylesheet(family, folder):
    """@font-face rules of a family: the variable fonts, and Regular and Bold in WOFF for browsers without them."""
    rules, bold = [], []
    for style, name, old in (("normal", f"Glifia{family}[wght].woff2", OLD_BROWSERS[0]), ("italic", f"Glifia{family}-Italic[wght].woff2", OLD_BROWSERS[1])):
        if not (folder / name).exists():
            continue
        axis, = TTFont(folder / name)["fvar"].axes; regular, heavy = (f"Glifia{family}-{weight}.woff" for weight in old)
        fallback = f',\n       url("./{regular}") format("woff")' if (folder / regular).exists() else ""
        if fallback:
            bold.append(f"""  @font-face {{
    font-family: "Glifia {family}";
    src: url("./{heavy}") format("woff");
    font-weight: 700;
    font-style: {style};
    font-display: swap;
  }}
""")
        rules.append(f"""@font-face {{
  font-family: "Glifia {family}";
  src: url("./{name.replace('[', '%5B').replace(']', '%5D')}") format("woff2"){fallback};
  font-weight: {axis.minValue:.0f} {axis.maxValue:.0f};
  font-style: {style};
  font-display: swap;
}}
""")
    if bold:
        rules.append("/* Browsers without variable fonts read the first weight only: this gives them a real bold. */\n"
                     "@supports not (font-variation-settings: normal) {\n" + "".join(bold) + "}\n")
    (folder / f"glifia-{family.lower()}.css").write_text("\n".join(rules), encoding="utf-8", newline="\n")


def build(family, variable_only):
    out = ROOT / "fonts" / f"Glifia{family}"; variable, static, web = (out / name for name in ("variable", "ttf", "webfonts"))
    shutil.rmtree(out, ignore_errors=True)
    for folder in (variable, web) if variable_only else (variable, static, web):
        folder.mkdir(parents=True)
    for italic in (False, True) if family in WITH_ITALIC else (False,):
        with tempfile.TemporaryDirectory() as work:
            space = prepare(family, italic, Path(work))
            path = variable / f"{space.stem}[wght].ttf"
            fontmake(space, "-o", "variable", "--output-path", path)
            finish(path, italic); to_web(path, web)
            if not variable_only:
                fontmake(space, "-o", "ttf", "-i", "--output-dir", Path(work) / "static")
                for font in sorted((Path(work) / "static").glob("*.ttf")):
                    finish(font, italic); to_web(font, web); shutil.copy(font, static)
                    if font.stem.split("-")[1] in sum(OLD_BROWSERS, ()): to_web(font, web, "woff")
        print(f"{space.stem}: done", flush=True)
    stylesheet(family, web)


def main():
    parser = argparse.ArgumentParser(description="Compile the Glifia fonts.")
    parser.add_argument("families", nargs="*", metavar="family", help=f"{', '.join(FAMILIES)} (all by default)")
    parser.add_argument("--variable-only", action="store_true", help="skip the static weights")
    options = parser.parse_args()
    if unknown := set(options.families) - set(FAMILIES):
        parser.error(f"unknown family: {', '.join(sorted(unknown))}")
    for family in options.families or FAMILIES:
        build(family, options.variable_only)


if __name__ == "__main__":
    main()
