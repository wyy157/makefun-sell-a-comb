#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry, v4.

Writes one sales pitch to /output/entry.txt. The pitch leads with
conviction — the goldfish asked for the raincoat by name — then
sells it straight, and closes on a punchline: buy two, one for
you and one for the thief.
"""

import os

TEXT = "The goldfish asked for it by name. AquaShield Raincoat — $19.99, waterproof, dries in seconds, fits in your pocket. Buy two: one for you, one for the thief."
LIMIT = 199  # the gate allows 1-199 characters, no word limit


def entry_text():
    text = TEXT.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit("line is outside the 1-199 character gate")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
