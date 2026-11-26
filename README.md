# The World Today — 25 November 2026

[![The World Today — news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b16-dense/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b16-dense/reward.svg)](https://make.fun/bounty/news-image-20261125)

One image that sums up the world's news of **Wednesday 25 November 2026**:
50 stories from 10 regions on a dense front page.

## The day in three headlines

1. **Trump hits 14 partners with new tariffs** — China faces 20%, the
   highest rate, on top of 25% from his first term; the EU gets 15%.
   The USTR acted after an 8-month Section 301 probe into excess
   factory capacity. The rate for China can rise to 40% if the trade
   truce expiring on 10 January collapses.
2. **AI chip selloff sinks the KOSPI 6.16%** — the index closes at
   4,697.51, down 308.52 points, erasing the previous day's 6.32%
   rally. Samsung falls 9.87%, SK Hynix 11.05%; foreign investors sell
   ₩1.9 trillion. The Nikkei drops 2.78% and Taiwan's Taiex about 5%.
3. **First foreign astronaut aboard Tiangong** — Shenzhou-24 docks
   3.5 hours after launch carrying Tang Hongbo, Wu Yi and Pakistan's
   Muhammad Zeeshan Ali, Pakistan's first astronaut in space. He spends
   5–10 days aboard and returns on Shenzhou-23.

Also on the page: the Bogor gold-mine flood (9 dead, 17 trapped), the
Hormuz tanker-mine claims, Houthi strikes on Riyadh and Ras Tanura,
Dell’s record Q3 ($54.9bn), the Dow’s first close above 50,000, the
Huawei verdict in Brooklyn, and the Beaver Supermoon. Every card
carries a certainty mark — C = confirmed, R = reported, CL = claimed.

## How it is built

- `gen.py` renders `entry.png` (1024×640) at build time with Pillow.
- `main.py` is the graded program: standard library only, it copies
  `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies the copy
  byte for byte (size + SHA-256 + PNG signature).

## License

MIT — see [LICENSE](LICENSE).
