[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/lxu5650-dotcom/makefun-news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/lxu5650-dotcom/makefun-news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Sum up 5 December 2026's world news in one image

Entry for the make.fun bounty
[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)
($100 USDC prize pool, ends Mon, Dec 7, 8:00 AM).

## What it does

`main.py` renders a deterministic 1024×1024 PNG summarising the seven
biggest world-news stories of Saturday, 5 December 2026:

1. Blast kills five at Russia's Sarov nuclear research centre
2. Former Trump adviser John Bolton jailed for six months
3. Trump: TSMC to lift US investment to $365bn
4. Bitcoin drops below $50,000
5. Gukesh held again in the World Chess Championship match
6. India raises its key rate to 6%
7. Russian strikes hit Kyiv, 25 killed

## Reproduce

```bash
python3 main.py   # writes output/entry.png
python3 main.py   # run twice: byte-identical output
```

Requirements: Python 3.13 (works on 3.12 too) and Pillow. No network
access, no clock, no randomness — the script embeds the news text and
renders with fixed fonts, so two runs produce identical bytes.

Output: `output/entry.png`, 1024×1024 PNG, under 1 MiB.
