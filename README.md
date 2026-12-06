# Saturday 5 December 2026 — The World in One Day

[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)

A one-page newspaper front page for Saturday 5 December 2026, built for the
`news-image-20261205` competition. v4 rebuilds the page on the proven winner
formula — giant date masthead, illustrated cards, numbered-pin world map,
one-line digest, DATE CHECK box — with every number on the page a hard
same-day fact.

## What it is

- **Giant date masthead** — "SATURDAY 5 DECEMBER 2026", with a story-count
  line stating that every item was checked against a report dated that day.
- **SATURDAY IN NUMBERS** — six hard same-day numbers: 12 killed in the
  Ukraine strikes; 25 missiles + 123 drones fired; 7 candidates on Gambia's
  ballot; 11,130 tents flooded in Gaza's Saturday storm; 1961, the last US
  military execution before today; 33 dead in the Odisha hooch tragedy.
- **3 big illustrated cards** — Russian strikes kill 12 in Ukraine (blackout
  skyline + power pylon); the Fort Hood firing-squad execution, the first US
  military execution since 1961; the Reko Diq mine siege ends with 8
  hostages dead. Each has a status label, a source tag, and a
  "Why it matters" line.
- **10 small illustrated cards** — Gambia votes with marbles, the Doha Forum
  opens, Gaza's tent camps flood, a Houthi missile is downed over Riyadh,
  Hadjar's maiden F1 pole, Chelsea 3–0 Liverpool, Greece's tax portal down
  after a cyber-attack, Zaporizhzhia's power line restored, Bolivia's diesel
  strike on day six, stones thrown at Machado's convoy.

- **A solid world map** with numbered pins for all 13 pictured stories,
  fanned with leader lines so every pin reads at 300px, plus a PIN KEY.
- **A UTC timeline** of the day, a **one-line digest** of 17 more verified
  stories, a **DATE CHECK** box naming adjacent-day stories deliberately
  left out, and a **HOW SURE ARE WE?** legend (OFFICIAL / CONFIRMED /
  REPORTED / CLAIM).

30 stories in total. Every scene is drawn with Pillow, never a photograph.
No market trivia, no cumulative tolls presented as the day's news.

## The date rule

Every story on the page happened or was first reported on Saturday
5 December 2026. Items from Friday 4 December or Sunday 6 December are
listed in the DATE CHECK box as excluded on purpose — including the F-16
down near Hormuz, the Fujian tunnel fire, the Sarov blast, the Havana
leaflet plane, the Shiveluch eruption, Nepal's flood-missing declaration,
Bolton's jailing, the Kim–Xi meeting, and the Abby Choi verdicts.

## How to run

```sh
python3 render.py            # draws entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the repository's
`entry.png` to `out/entry.png`. The image is 1024×1024, 171,938 bytes,
and the copy is byte-identical on every run — no network, no randomness.
`render.py` redraws the same bytes on every run.
