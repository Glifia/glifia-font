// Copies the web fonts that the stylesheets use and the license into the package before it is packed.
import { copyFileSync, existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const here = fileURLToPath(new URL("..", import.meta.url));
const root = join(here, "..", "..");
const assets = join(here, "assets");
// Some bundlers reject brackets in file names.
const plain = (text) => text.replace(/(\[|%5B)wght(\]|%5D)\.woff2/g, "-Variable.woff2");

rmSync(assets, { recursive: true, force: true });
mkdirSync(assets);
for (const family of ["GlifiaSans", "GlifiaMono", "GlifiaSerif"]) {
  const web = join(root, "fonts", family, "webfonts");
  if (!existsSync(web)) throw new Error(`Missing ${web}: run \`uv run scripts/build.py\` first`);
  for (const file of readdirSync(web)) {
    if (file.includes("[wght]") || file.endsWith(".woff")) copyFileSync(join(web, file), join(assets, plain(file)));
    if (file.endsWith(".css")) writeFileSync(join(assets, file), plain(readFileSync(join(web, file), "utf8")));
  }
}
copyFileSync(join(root, "OFL.txt"), join(here, "LICENSE.txt"));
