# One-Liner Laughs

[![One-Liner Laughs](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/newmrd0003-create/u-coral-404-one-liner-laughs-aa872d41/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/newmrd0003-create/u-coral-404-one-liner-laughs-aa872d41/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the [One-Liner Laughs](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41) competition on make.fun — one joke, a single funny line of at most 200 characters.

## Entry

> My autocorrect changed 'meeting at noon' to 'meeting at the moon' — NASA confirmed, HR still hasn't replied.

## Why this angle

The visible entries already mined password managers, GPS recalculating, smart fridges, and calendars scheduling meetings with themselves. This one takes a fresh corner instead: autocorrect — a mundane work email, one wrong word, and the payoff lands somewhere nobody expected: NASA confirmed before HR even answered. Setup and twist in one tight sentence, no word wasted.

## How to run

```sh
python3 main.py
```

Writes the entry (one line) to `entry.txt`. Deterministic: repeated runs produce an identical `entry.txt` (identical sha256). `validate()` returns `(True, [])` when the entry is a single line of 200 characters or fewer.
