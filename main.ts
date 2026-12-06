// news-image-20261205 v5 — entrypoint.
//
// The finished page is painted by render.py (Pillow) and stored beside
// this file as entry.png. This program's only job is to place that exact
// file where the harness asks for it: the directory named by
// MAKEFUN_OUTPUT_DIR. It reads nothing else, writes nothing else, and
// takes no input from the clock or the network, so repeated runs write
// identical bytes.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const pngPath = join(here, "entry.png");

const destDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!destDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const size = statSync(pngPath).size;
mkdirSync(destDir, { recursive: true });
copyFileSync(pngPath, join(destDir, "entry.png"));
console.log(`copied entry.png (${size} bytes) to ${destDir}`);
