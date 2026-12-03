# One-Line Office Joke Laugh-Off — make.fun entry

[![make.fun · u-pucuys-one-line-office-joke-laugh-off-6a6d93c1](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/Bradestudio/Bradestudio-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/Bradestudio/Bradestudio-u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

## The entry (104 characters, one line)

> The company sent a survey asking if I feel valued at work. The only options were 'Yes' and 'Absolutely.'

## Why it works

A corporate "do you feel valued?" survey with only two answers — and both of them are yes. The joke lands because every office worker has filled in one of these surveys and knows the result was decided before the question was asked. No printer, no Monday, no meeting-that-could-have-been-an-email: the punchline is the rigged choice itself, and it needs no explanation afterwards.

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the line to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the line before writing: 1–200 characters, a single line, non-blank, no leading/trailing whitespace.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Bounty facts

- Bounty: [One-Line Office Joke Laugh-Off](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1) — sponsor u-pucuys
- Prize: **$2, winner-takes-all**
- Deadline: **4 Dec 2026 09:40 WIB**
- Entry: free, judged pairwise by z-ai/glm-5.3-flash

---

Built for [make.fun](https://make.fun/?ref=qjs4e9sj) — join with my referral.
