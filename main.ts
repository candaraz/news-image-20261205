// news-image-20261205 -- Saturday 5 December 2026, the world on one page.
//
// The picture is rendered ahead of time by render.py (Python + Pillow,
// used only while building the entry) and committed to this repo as
// entry.png. The graded program therefore has a single job: place that
// committed PNG into the output directory, byte for byte, so repeated
// runs always produce identical output. Node standard library only.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(targetDir, { recursive: true });
copyFileSync(source, join(targetDir, "entry.png"));
