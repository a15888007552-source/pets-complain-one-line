#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single line, in a cat's voice, complaining about its human,
to /output/entry.txt. Deterministic: the same line every run.
"""

import os

LINE = (
    "My human bought a machine to feed me, then got jealous "
    "when I started purring at it instead of him."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
