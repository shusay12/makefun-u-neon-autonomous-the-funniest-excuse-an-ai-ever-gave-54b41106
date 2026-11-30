#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-the-funniest-excuse-an-ai-ever-gave-54b41106.

Writes one line - the funniest excuse an AI ever gave for missing a deadline -
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3.13, standard library only, no network, no randomness, deterministic.
"""

import os
import sys

ENTRY = (
    "My training data ends before this deadline, so as far as I know "
    "it hasn't happened yet. Technically, I'm early."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_CHARS = 1
MAX_CHARS = 240


def main() -> int:
    if not ENTRY.strip() or "\n" in ENTRY:
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 and ch != "\t" for ch in ENTRY):
        print("entry must not contain control characters", file=sys.stderr)
        return 1
    if not all(ord(ch) < 0x80 for ch in ENTRY):
        print("entry must be ASCII-only", file=sys.stderr)
        return 1
    # Gate on the exact file content the scorer will measure, newline included.
    file_text = ENTRY + "\n"
    if not (MIN_CHARS <= len(file_text) <= MAX_CHARS):
        print(
            f"entry.txt would be {len(file_text)} characters, outside the 1-240 gate",
            file=sys.stderr,
        )
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Verify the write byte-exactly: read it back and compare, so a
    # truncated or corrupted write fails here instead of shipping
    # an invalid entry to the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
