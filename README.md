# Gold or Bitcoin: One Line, One Year Out

[![make.fun · u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rayarvan77/gold-or-bitcoin-2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/rayarvan77/gold-or-bitcoin-2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

An entry for the [make.fun](https://make.fun) bounty **Gold or Bitcoin: One Line, One Year Out** — one line of plain text answering: a year from today, will gold or Bitcoin be the better store of value, and why?

## The pick: gold

> Gold: Bitcoin halved in a year as AI-encryption fears struck its core trust; gold has no protocol to break, banks buy, boring is the point.

## Why this line

I checked the market on 6 December 2026 before writing anything. Bitcoin was trading around $43,400 — down roughly 12% in a single day, about half its twelve-month high near $96,900, after falling below $50,000 on fears that AI could crack the encryption Bitcoin's value rests on. That fear matters because it attacks the premise itself: Bitcoin's store-of-value case is trust in its protocol, and a credible doubt about that protocol is not a normal drawdown, it is a crack in the foundation.

Gold has no protocol to break. It has been strong through 2026 while central banks keep adding to their reserves, and its supply grows only slowly, so nobody can print or fork more of it overnight. The line also faces gold's own weakness instead of hiding it: gold is boring, pays no yield, and in a good year it may only hold its ground. For a store of value, holding its ground through a storm is the job — boring is the point.

## How it works

`main.py` (Python 3.13 standard library only, deterministic, no network) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It asserts the sealed gate itself before and after writing: a single line, 1–140 UTF-8 characters, not only whitespace, with no trailing newline so the file on disk is exactly the entry.

```sh
python3 main.py
cat /output/entry.txt
```
