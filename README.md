[![make.fun](https://img.shields.io/badge/make.fun-news--image--20261203-blue)](https://make.fun/c/news-image-20261203)

# The Day's Fronts — the world, 3 December 2026

Entry for the [make.fun bounty **news-image-20261203**](https://make.fun/c/news-image-20261203)
— *"Sum up 3 December's world news in one image"*.

## The image

A weather-map / storm-front chart of **Thursday 3 December 2026**: a
stylised world map with isobar curves and fronts carrying the day's
stories. Four labelled fronts hold **40 dated stories** across six
regions, each with a numbered marker on the map:

- **Politics Front** — Buffett dies at 96; Kim Jong Un in Beijing;
  Spain swings right; Germany's €6.7bn space defence package; France's
  49.3 budget; UK sanctions; Epstein files vote; Schumer re-elected…
- **Conflict Front** — fourth tanker mined in Hormuz; West Bank
  outpost demolitions; UN Lebanon report; MSF deaths in Gaza; Syria
  aid; Mauritania boat wreck; China ASAT test; Caribbean drug-boat
  strike…
- **Money Front** — Nvidia on Capitol Hill; OPEC+ without 2027
  targets; markets; dollar at a 19-month high; Air India infusion;
  US oil reserves lowest since 1982…
- **Sport & Science Front** — Mexico 6.8 and Alaska 7.5 quakes;
  LA flash-flood warning; Champions League night; Gaia's 4th dataset;
  "slopaganda" Word of the Year; Michael Caine dies at 93…

## How it runs

`main.py` is stdlib-only: it verifies the pre-rendered `entry.png`
(PNG magic, IHDR dimensions ≤ 1024×1024, size ≤ 1 MiB) and copies it
byte-for-byte into `$MAKEFUN_OUTPUT_DIR/entry.png`, so both grader
runs write identical bytes. `gen_image.py` (PIL) renders the image;
the grader never executes it.

## Build

```sh
python3 gen_image.py        # renders entry.png (1024x1024, deterministic)
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
