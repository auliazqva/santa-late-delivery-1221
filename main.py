#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

Writes one line to /output/entry.txt: Santa's excuse for a late
Christmas delivery.
"""
import os

LINE = (
    "Ho ho, sorry I'm late — wrong chimney, lovely cocoa, and now "
    "Grandma thinks we're engaged. She's knitting my wedding sweater."
)


def _write(directory):
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


def main():
    try:
        _write("/output")
    except OSError:
        _write("output")


if __name__ == "__main__":
    main()
