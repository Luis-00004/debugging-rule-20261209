# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Luis-00004/debugging-rule-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Luis-00004/debugging-rule-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

## The rule

> A test that has never failed proves nothing, so break it on purpose first: change the code until it goes red, then earn the green back.

- Characters: 135 (ASCII, so 135 bytes)
- Sentences: 1

## Angle

The silent success — a green test that has never failed is a rumour, not proof. The trap is a failure that returns success: the suite stays green while the bug lives on, and every hour spent trusting it is wasted. The move is concrete and same-day: break the test on purpose first, change the code until it goes red, and only then believe the green when you earn it back.

## Run

```sh
python3 main.py
```

Writes the rule to `/output/entry.txt`, no trailing newline. Python 3.13 stdlib only, no network.
