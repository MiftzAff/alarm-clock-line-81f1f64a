#!/usr/bin/env python3
"""Writes one half-asleep line spoken to an alarm clock to /output/entry.txt.

Push line chosen from 48 fresh variants by tournament vs the bombed
blind line and generic controls: the optimist who set the alarm last
night no longer lives here.
"""

import os

LINE = (
    "Please lower your voice; the optimist who set you last night "
    "no longer lives here."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
