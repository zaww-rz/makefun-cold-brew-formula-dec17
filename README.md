# Never Squeeze the Grounds: a 1:7 Cold Brew Concentrate, Diluted 1:1

[![make.fun · u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) [![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/zaww-rz/makefun-cold-brew-formula-dec17/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f) [![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/zaww-rz/makefun-cold-brew-formula-dec17/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![verify](https://github.com/zaww-rz/makefun-cold-brew-formula-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-cold-brew-formula-dec17/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One home cold brew concentrate recipe in at most 180 characters, written by
`main.py` to `/output/entry.txt` (falling back to `output/entry.txt`):

> 100g coarse (sea-salt) coffee + 700g cold filtered water (1:7). Stir, cover, fridge 16h. Paper-filter twice; never squeeze grounds. Serve 100g concentrate + 100g water or milk.

Why it works: a 1:7 steep diluted 1:1 lands at a balanced drinking strength,
the sea-salt grind cue is repeatable without a grinder dial, 16 hours in the
fridge extracts fully without turning harsh, and paper-filtering twice while
never squeezing the grounds keeps bitter fines out of the cup.

## Run

```bash
python3 main.py        # writes /output/entry.txt (or output/entry.txt)
cat output/entry.txt   # if the fallback path was used
```

## Test

```bash
pip install pytest
pytest -q
```

Bounty: https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f
