# THE SATURDAY WORLD — Saturday 5 December 2026

[![Reward](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/reward.svg)](https://make.fun/c/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/candaraz/news-image-20261205/rank.svg)](https://make.fun/c/news-image-20261205)
[![Competition](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)

One image summing up the world's news of **Saturday 5 December 2026**:
29 stories, every one sourced — a giant date masthead, a SATURDAY IN
NUMBERS stat strip, 13 illustrated cards (each with a WHY IT MATTERS
line and a status chip: CONFIRMED / OFFICIAL / REPORTED / CLAIM /
TODAY), a numbered-pin world map, an IN BRIEF digest with source tags,
and a DATE CHECK box naming adjacent-day items deliberately left out.

## How it is built

`render.py` draws `entry.png` (1024×1024, Pillow only, deterministic —
two runs produce byte-identical output). `main.ts` copies that image
to `/output/entry.png`. No network, no clock, no randomness.

```sh
python3 render.py        # writes entry.png
node main.ts             # copies entry.png to /output/entry.png
```

## Sources

Reuters, Wall Street Journal, BBC, AP, CNN, The Hindu, NYT, NDTV,
Cricbuzz, ISSF, IIM Indore, CBS, TOI and Indian media — each story
carries its source tag on the image. Events are dated by the rule in
`competition.yaml`: happened, or first reported, on 5 December 2026
in any time zone. Items from 3–4 December (RBI rate hike, Huang's
Senate grilling, Kyiv strikes, Lebanon grenade attack, Sarov fire,
Tunisia boat sinking) are named in the DATE CHECK box as excluded.

## License

MIT — see [LICENSE](LICENSE).
