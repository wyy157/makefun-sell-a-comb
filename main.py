#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — make.fun entry.

Writes a single sales line to /output/entry.txt. The line sells
something absurd to the person who needs it least: a raincoat to a
fish. It plays the pitch dead straight — price, reason, nudge — and
lets the laugh land in the last few words.
"""


def sales_line():
    return (
        "The $19.99 AquaShield Raincoat: fully waterproof, dries in "
        "seconds, fits in your pocket. Fish tested, fish approved - "
        "buy one for yourself, and one for the goldfish."
    )


MAX_CHARS = 199


def main():
    line = sales_line()
    if not line or not line.strip():
        raise SystemExit("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters, over the {MAX_CHARS} limit")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
