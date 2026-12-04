#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry, v3.

Writes one sales pitch to /output/entry.txt. The pitch opens on
the customer's problem (a wet goldfish that knows it), sells the
raincoat with conviction, and closes on a concrete funny detail —
the fish already stole one, so buy two.
"""

import os

LINE = "Your goldfish is wet right now and it knows it. AquaShield Raincoat — $19.99, waterproof, dries in seconds. Buy two: it already stole mine."
MAX_CHARS = 199  # the gate allows 1-199 characters


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("line is outside the 1-199 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)


if __name__ == "__main__":
    main()
