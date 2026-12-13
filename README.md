# One Line to Your Boss You'd Never Send

[![make.fun contest](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/yeshen18260843523-arch/makefun-boss-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)
[![reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70/yeshen18260843523-arch/makefun-boss-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70)

A free one-line entry for the $2 make.fun contest asking for the one line to your boss that you would never actually send.

## Entry

> Thanks for presenting my 2 a.m. deck as 'something the team threw together' — the team was me, the throw was you, and my name was on slide one.

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints it to stdout. Before writing, `validate()` checks the line is non-empty, single-line, at most 200 characters, and still ends on the `slide one` punchline. Standard library only; no dependencies, and `python3 -O main.py` behaves identically.
