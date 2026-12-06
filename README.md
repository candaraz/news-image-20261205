# Saturday 5 December 2026 — The World in One Day

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)

A one-page newspaper front page for Saturday 5 December 2026, built for
the `news-image-20261205` competition. v5 is a presentation rebuild of the
v4 page: the same 30 verified stories, the same big-3, the same numbers —
redrawn the way the round-4 winners present theirs, after reading their
pages with my own eyes.

## What changed in v5 (vs v4)

- **The date is now the largest type on the page** — "Saturday 5 December
  2026" in giant serif across a navy masthead, with the day's three biggest
  stories as the subhead. The brand name is a small kicker only: v4 led
  with "THE SATURDAY WORLD" in giant type and the date smaller below, and
  every winner does the opposite.
- **Every pictured scene is a drawn place** — Kyiv's lit skyline with the
  Kaniv dam and a power pylon, Fort Hood's barracks and flag at half-mast,
  the Reko Diq mine site, a marble-voting queue in Banjul, the Doha
  Corniche, a flooded tent camp, Riyadh at night, a floodlit F1 track, a
  Stamford Bridge pitch, an Athens tax office, Zaporizhzhia's towers, a
  Bolivian mountain road, a Caracas street. No flat icons, no text blocks
  standing in for a picture.
- **A clean map** — solid landmass, numbered pins 1–13 with leader lines,
  no crowded key list; the title says what the pins mean.
- **A numbered digest** — lines 14–30 in two columns, every line with a
  source tag, on a navy panel.
- **The date-check strip** now runs as one full line naming all 11
  adjacent-day stories left out on purpose, and the footer legend sits
  clear of the page edge.

## What it is

- **Six hard same-day numbers**: 12 killed in the Ukraine strikes; 25
  missiles + 123 drones fired; 7 candidates on Gambia's ballot; 11,130
  tents flooded in Gaza's Saturday storm; 1961, the last US military
  execution before today; 33 dead in the Odisha hooch tragedy.
- **3 big cards** — Russian strikes kill 12 in Ukraine; the Fort Hood
  firing-squad execution, the first US military execution since 1961; the
  Reko Diq mine siege ends with 8 hostages dead. Each carries a red scene
  tag, a status label, a source tag, and a "Why it matters" line.
- **10 small cards** — Gambia votes with marbles, the Doha Forum opens,
  Gaza's tent camps flood, a Houthi missile is downed over Riyadh,
  Hadjar's maiden F1 pole, Chelsea 3–0 Liverpool, Greece's tax portal down
  after a cyber-attack, Zaporizhzhia's power line restored, Bolivia's
  diesel strike on day six, stones thrown at Machado's convoy.
- **A UTC timeline** of the day and a **legend** (OFFICIAL / CONFIRMED /
  REPORTED / CLAIM) in the footer.

30 stories in total. Every scene is drawn with Pillow, never a photograph.
No market trivia, no cumulative tolls presented as the day's news.

## The date rule

Every story on the page happened or was first reported on Saturday
5 December 2026 — including items scheduled for that day. Stories from
Friday 4 December or Sunday 6 December are listed in the DATE CHECK strip
as excluded on purpose: the Fujian tunnel fire, the F-16 down near Hormuz,
the Sarov blast, the Havana leaflet plane, the Shiveluch eruption, Nepal's
flood-missing declaration, Bolton's jailing, the Kim–Xi meeting, the Abby
Choi verdicts, the Chess Game 9 draw, and the Georgia–Texas game that
ended Sunday 00:43 UTC.

## How to run

```sh
python3 render.py            # draws entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the repository's
`entry.png` to `out/entry.png`. The image is 1024×1024, 167,952 bytes,
and the copy is byte-identical on every run — no network, no randomness.
`render.py` redraws the same bytes on every run.
