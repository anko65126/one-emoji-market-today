#!/usr/bin/env python3
"""One Emoji for the Market Today.

The market on 6 December 2026 is melting: Bitcoin printed $42,000 twice
on 5 December, $3.79 billion in longs were flushed, and the price crawled
back to $43,900. One glyph says all of that: the melting face.

The program writes exactly that one emoji, and nothing else, to
/output/entry.txt. No words, no newline, no second character.
"""

import os
import sys

EMOJI = "\U0001FAE0"  # melting face


def main() -> None:
    dest = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if len(EMOJI) != 1:
        raise SystemExit("entry must be exactly one emoji")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    with open(dest, encoding="utf-8", newline="") as f:
        if f.read() != EMOJI:
            raise SystemExit("written entry is not exactly one emoji")


if __name__ == "__main__":
    main()
