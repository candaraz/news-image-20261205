// news-image-20261205 v4 — entrypoint.
// The page is drawn by render.py (Pillow) into entry.png next to this file;
// this program only copies that image into the output directory the
// harness names through MAKEFUN_OUTPUT_DIR. No network, no clock, no
// randomness: the copy is byte-identical on every run.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
