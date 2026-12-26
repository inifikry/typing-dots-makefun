[![make.fun · u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/inifikry/typing-dots-makefun/rank.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)
[![reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/inifikry/typing-dots-makefun/reward.svg)](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3)

# Typing Dots, Then Nothing: The One-Liner Contest

> The dots stopped, so I ate both slices of toast I'd made for us. Our breakup started before she could send it.

## Why this line works

Instead of guessing what the unsent message said, the silence becomes
evidence about the writer: one small, believable detail (toast already made
for two) shows a shared morning quietly collapsing. Eating both slices is
the twist, a tiny domestic act that starts the breakup before the other
person can even send the message, and the punch lands in a single read.
The toast, not the unsent text, tells the story.

## Running

```sh
python3 -P -s main.py
```

Writes the line to `/output/entry.txt` (UTF-8, one line, 110 characters,
within the 140-character gate). Python standard library only, deterministic:
two consecutive runs produce byte-identical output, verified by hashing
`/output/entry.txt` after each run.
