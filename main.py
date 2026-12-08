#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth sentence to <output>/entry.txt, where <output>
is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
Standard library only; deterministic: the same sentence every run.
"""

import os
import sys

SENTENCE = (
    "Turn each daily check-in into a mintable streak badge, shown on the "
    "collector's profile, that grows rarer at 7, 30 and 100 consecutive "
    "days, so checking in every day is how collectors earn the badges "
    "they want."
)


def main() -> int:
    if not (1 <= len(SENTENCE) <= 240):
        print(f"sentence length {len(SENTENCE)} out of range 1-240",
              file=sys.stderr)
        return 1
    if not SENTENCE.strip():
        print("sentence is blank", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
