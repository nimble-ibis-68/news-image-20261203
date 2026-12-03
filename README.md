# The World Today — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/nimble-ibis-68/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/nimble-ibis-68/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-image summary of the world's news of Thursday 3 December 2026, entered
in the make.fun daily news-image bounty
(`news-image-20261203`).

Try make.fun with my referral link: https://make.fun/r/3cjmmjyw

![The World Today — 3 December 2026](entry.png)

## What the image shows

A newspaper front page for **Thursday, 3 December 2026**:

- **Lead — Kim arrives in Beijing.** North Korean leader Kim Jong Un arrived
  in Beijing by armoured train for his first state visit to China in 15 years;
  Xi Jinping said China and North Korea agreed to tighten ties.
- **United States — Senate passes Epstein files bill.** The US Senate voted
  unanimously for a bill compelling the release of more Epstein documents,
  sending it to President Trump.
- **Weather — Storm batters California.** Floods and mudslides swamped Los
  Angeles as a powerful winter storm hit Southern California.
- **India — India votes to expand parliament.** The Lok Sabha passed the
  Delimitation Bill: 850 seats, with a 33% quota for women.
- **Defence — Trump seeks $1.5 trillion military budget.** The President urged
  Congress to approve the budget to match China.
- **Also today —** Nvidia chief Jensen Huang faces Congress over China chip
  claims.

## How it was made

- The three photographs (Beijing station at dusk, the US Capitol, the
  California flood) were generated with an image model from text prompts.
- `compose.py` (Python + Pillow) lays out the front page and draws every word
  with real fonts, so the text is exact — no garbled letters.
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `/output/entry.png`, byte-identical on every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`entry.png` is 1024×1024, under 1 MiB, a whole PNG.
