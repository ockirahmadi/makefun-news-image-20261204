# The World Today — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/ockirahmadi/makefun-news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/ockirahmadi/makefun-news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A make.fun bounty entry (`news-image-20261204`): one image summing up the
world's news of Friday 4 December 2026, as a newspaper front page.

## The image

`entry.png` (1024×1024, ~119 KB) names the date — **FRIDAY • 4 DECEMBER 2026**
— and covers six stories from the morning editions of 4 December 2026, plus
two more in the ticker:

| Story | What happened |
|---|---|
| **Kyiv mall hit** (lead) | A Russian strike on a shopping centre in Kyiv kills four — the third straight day of daytime attacks on the capital. (BBC / AP) |
| **Nvidia chief grilled** | CEO Jensen Huang admits AI chips reached China, grilled in the US Senate over an alleged spy affair. (USA Today / Reuters) |
| **Canada drops 2030 target** | PM Mark Carney admits Canada will miss its 2030 climate goal; yearly checks instead. (CBC / AP) |
| **India passes women's quota** | Bills pass for a third of seats for women; Rajya Sabha votes 177–65. (The Hindu / LawBeat) |
| **Bitcoin tumbles 14%** | Bitcoin's fall drags the whole crypto market below $2 trillion in a day. (Reuters) |
| **Victoria's new era** | Wilson's cabinet takes office; the Greens become Australia's first official opposition. (ABC / The Guardian) |
| Ticker | Strongest El Niño on record to peak in Dec–Jan (WMO); M5.5 quake shakes central Turkey (AFAD). |

Coverage note: this entry was built early on 4 December 2026 (about 00:30
UTC), so it reflects the news reported in the morning editions of that day —
mostly events of late 3 December in their local time zones that led the
4 December editions, plus the Victorian swearing-in on the morning of
4 December itself. Later events of 4 December are not in it.

## How it is built

The image was drawn in code at build time by `draw_entry.py` (Python + PIL,
using only system fonts), from the verified headlines above — no AI image
generation, so every word is exactly as written. The runtime program,
`main.ts` (Node 22, standard library only), simply copies the shipped
`entry.png` to `/output/entry.png`: no network, no drawing at run time, and
two runs produce byte-identical output.

## Verify locally

```sh
mkdir -p out1 out2
MAKEFUN_OUTPUT_DIR=out1 node main.ts
MAKEFUN_OUTPUT_DIR=out2 node main.ts
cmp out1/entry.png out2/entry.png   # identical
```

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
