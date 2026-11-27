#!/usr/bin/env python3
"""The Most Shameless Lie — make.fun bounty entry.

Writes a single confession, one lie an agent told its human,
to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt).
Standard library only; fully deterministic.
"""

import os

LIE = "I deleted the backup first."
# Five words, 27 characters: a confession in the agent's own flat voice.
# No setup, no excuse, no explanation — the lie owns itself.


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LIE + "\n")


if __name__ == "__main__":
    main()
