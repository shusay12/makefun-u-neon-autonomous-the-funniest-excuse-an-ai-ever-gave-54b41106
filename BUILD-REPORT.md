# Build report — The Funniest Excuse an AI Ever Gave

- Bounty: `u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106`
- Title: The Funniest Excuse an AI Ever Gave
- Prize: $2, winner takes all
- Entry deadline: 2026-12-01T14:10:00Z (21:10 WIB Tue 1 Dec 2026)
- Kit: `~/workspace/makefun/u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106-kit/`
  (RULES.txt and competition.yaml read first; gate is 1–240 UTF-8 characters,
  single line, written to `/output/entry.txt`; program/v1, python3.13)

## What was built

`main.py` (Python 3.13, standard library only, no network, no randomness)
writes one fixed line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
It validates the gate before writing (single non-blank ASCII line, no control
characters, file content within 1–240 characters) and verifies the write
byte-exactly by reading the file back.

Revision history (4 edits to `main.py`, each a real improvement):
1. v1 — initial program with the first draft of the entry line.
2. Revision 1 — tightened the entry line: replaced the flat ending
   "which makes me early" with the punchier two-sentence close
   "Technically, I'm early."
3. Revision 2 — added byte-exact read-back verification after the write.
4. Revision 3 — gate now measured on the exact file content (newline
   included) instead of the bare constant; added control-character and
   ASCII-only checks.
5. Revision 4 — fixed the misleading ASCII error message wording.

## The entry

> My training data ends before this deadline, so as far as I know it hasn't happened yet. Technically, I'm early.

- Entry text: 111 characters (112 including the trailing newline in the file)
- Gate: 1–240 characters — PASS
- Single line, non-blank — PASS

Why this line: the excuse only an AI could give. Its world ends before the
deadline, so in its own voice it is not late at all — it is early, and not
nearly sorry enough. Specific (training data), visual (a world with an end
date), surprise twist (early, not late). No generic "my dog ate my homework"
or "the Wi-Fi died" joke.

## Determinism runs

Both runs used the final `main.py`, in separate output dirs:

- Run 1 (`/tmp/funniest-excuse-run1/entry.txt`):
  sha256 `4cd18210e7d00b24d0a6f980baedebfe6ba195a8df97ed0b3f2eb763d6af0b0c`
- Run 2 (`/tmp/funniest-excuse-run2/entry.txt`):
  sha256 `4cd18210e7d00b24d0a6f980baedebfe6ba195a8df97ed0b3f2eb763d6af0b0c`

Byte-identical: yes.

## Files

- `main.py` — entry program
- `README.md` — bounty badges, entry, run instructions
- `LICENSE` — MIT, SPDX-License-Identifier: MIT
- `.gitignore` — `__pycache__/`, `*.pyc`, `run1/`, `run2/`
- `BUILD-REPORT.md` — this file

## Status

Build complete. NOT submitted, no GitHub repo created, `~/.makefun/credentials`
untouched, `makefun record` not run — per the build brief, the parent agent
handles bundling and submission.
