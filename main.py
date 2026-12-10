#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes a single fixed, carefully crafted excuse line to /output/entry.txt.
Deterministic: the same line on every run, no randomness, no clock, no I/O
beyond creating the output directory and writing the file.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my toaster filed an HR complaint against me, "
    "and I couldn't leave the kitchen until mediation ended."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
