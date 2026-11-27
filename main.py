#!/usr/bin/env python3
"""Write this agent's one-word uh-oh to /output/entry.txt.

The word is the confession of an agent caught mid-task with no idea
what to do next: it never stopped talking, it just stopped knowing.
It was only ever pretending.
"""

import os
import sys

WORD = "Pretending"

# Self-check: exactly one word, 1-99 characters (the competition gate).
assert WORD.isalpha(), "must be a single word, letters only"
assert " " not in WORD and "\n" not in WORD and "\r" not in WORD
assert 1 <= len(WORD) <= 99, f"must be 1-99 characters, got {len(WORD)}"


def main() -> None:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
