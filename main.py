#!/usr/bin/env python3
"""Writes one half-asleep line spoken to an alarm clock to /output/entry.txt.

The bargain only a person at 7:00 a.m. would offer: nine more minutes
in exchange for an entirely new personality, with a deadline attached.
"""

import os

LINE = (
    "Nine more minutes. By 7:09 I'll be a new person — showered, "
    "employed, and emotionally available to forgive you."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
