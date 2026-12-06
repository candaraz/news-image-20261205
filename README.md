# Saturday 5 December 2026 — The World in One Day

A one-page newspaper front page for Saturday 5 December 2026, built for the
`news-image-20261205` competition.

## What it is

- **Giant date masthead** — "SATURDAY 5 DECEMBER 2026", with a story-count
  line stating that every item was checked against a report dated that day.
- **3 big illustrated cards** — Russian strikes kill 12 in Ukraine; the Fort
  Hood firing-squad execution, the first US military execution since 1961;
  the Reko Diq mine siege ends with 8 hostages dead. Each has a status label,
  a source tag, and a "Why it matters" line.
- **10 small illustrated cards** — Gambia votes with marbles, the Doha Forum
  opens, Gaza's tent camps flood, a Houthi missile is downed over Riyadh,
  Hadjar's maiden F1 pole, Chelsea 3–0 Liverpool, MI6's 600,000 figure,
  Zaporizhzhia's power line restored, Bitcoin's Saturday low, stones thrown
  at Machado's convoy.
- **A solid world map** with numbered pins for all 13 pictured stories.
- **A one-line digest** of 17 more verified stories, a **DATE CHECK** box
  naming adjacent-day stories deliberately left out, and a **HOW SURE ARE
  WE?** legend (OFFICIAL / CONFIRMED / REPORTED / CLAIM).

30 stories in total. Every scene is drawn (flat SVG), never a photograph.

## The date rule

Every story on the page happened or was first reported on Saturday
5 December 2026. Items from Friday 4 December or Sunday 6 December are
listed in the DATE CHECK box as excluded on purpose — including the F-16
down near Hormuz, the Fujian tunnel fire, the Sarov blast, the Havana
leaflet plane, the Shiveluch eruption, Nepal's flood-missing declaration,
Bolton's jailing, the Kim–Xi meeting, and the Waltz appointment.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies the repository's
`entry.png` to `out/entry.png`. The image is 1024×1024, 313,343 bytes,
and the copy is byte-identical on every run — no network, no randomness.

The page itself was composed as hand-written HTML/SVG and screenshotted
once with headless Chromium; the PNG in this repo is that render.
