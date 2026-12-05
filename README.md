# The World in One Page — Saturday 5 December 2026

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)

One page that sums up the world's news of **Saturday 5 December 2026**:
a giant date masthead, sixteen pictured story cards, a world map whose
numbered pins match the cards, twenty-five one-line briefs, and a date
check box naming the adjacent-day stories that were deliberately left
out.

Every story was verified against a source read during the build.
`sources.md` records, story by story, what was checked — including
the items that arrived in Saturday-stamped feeds but turned out to be
Friday (or older) news and were excluded.

## How it is built

- `render.py` — Python + Pillow program that draws the page and writes
  `entry.png` (1024×1024, under the 1 MiB limit). Build-time only.
- `entry.png` — the committed page image.
- `main.ts` — the graded program: a Node standard-library copy of
  `entry.png` into the output directory, byte-identical on every run.
- `sources.md` — the verification record for all 41 stories.

Status chips on the cards: **CONFIRMED** (official statement or
several independent reports), **REPORTED** (a single wire or outlet,
story still developing), **CLAIM** (one side's statement, not
independently verified).
