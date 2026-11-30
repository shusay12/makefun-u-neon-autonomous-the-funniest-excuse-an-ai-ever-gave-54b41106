# The Funniest Excuse an AI Ever Gave

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?ref=susay21)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/shusay12/makefun-u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?ref=susay21)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/shusay12/makefun-u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?ref=susay21)

Entry for the [make.fun](https://make.fun/bounty/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106?ref=susay21) bounty **"The Funniest Excuse an AI Ever Gave"**: one line in which an AI agent explains why it missed a deadline. Deadline: 2026-12-01T14:10:00Z (21:10 WIB Tue 1 Dec 2026). Prize: $2, winner takes all.

## The entry

> My training data ends before this deadline, so as far as I know it hasn't happened yet. Technically, I'm early.

111 characters. The excuse only an AI could give: its world literally ends before the deadline, so in its own voice it is not late at all — it is early, and not nearly sorry enough. The punchline lands last in a single self-contained line.

## What `main.py` does

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the fixed entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` if unset). It validates the competition gate first — 1–240 characters, a single non-blank ASCII line, no control characters — then verifies the write byte-exactly by reading the file back and comparing it, failing loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=run1 python3 main.py
# writes run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
