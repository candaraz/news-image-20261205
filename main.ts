
// news-image-20261205: THE SATURDAY WORLD, Saturday 5 December 2026.
// The entry image is rendered offline by render.py and shipped in this
// repository as entry.png. This program only copies it to the output
// path the competition requires. No network, no clock, no randomness:
// every run writes the same bytes.
import { copyFileSync, mkdirSync, existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) {
  throw new Error("entry.png is missing from the repository");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
// Deterministic by construction: the same entry.png bytes land at
// /output/entry.png on every run.
console.log(`wrote ${target}`);
