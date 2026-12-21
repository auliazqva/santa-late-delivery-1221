#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — North Pole workshop dispatch.

Filed from the sleigh, somewhere over a very patient rooftop:

    One (1) chimney, wrong. One (1) cocoa, lovely. One (1) cookie,
    offered in the usual spirit of Christmas Eve hospitality and
    received, apparently, as a marriage proposal. Grandma has
    already cast on the wedding sweater. There is no undoing a
    cast-on row; the elves checked. Twice.

This program writes Santa's one-line excuse to /output/entry.txt
(falling back to ./output/entry.txt when /output is unavailable).
The line is deliberately kept inside the bounty gate of 1-140
characters: long enough for a wrong turn, a warm drink, and an
accidental engagement — short enough to read before the reindeer
start stamping.
"""

import os

LINE = (
    "Ho ho, sorry I'm late — wrong chimney, lovely cocoa, and Grandma "
    "took my cookie as a proposal. She's already knitting my wedding sweater."
)


def _write(directory: str) -> None:
    """Write the excuse line into ``directory``/entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


def main() -> None:
    """Deliver the excuse, preferring the bounty output directory."""
    try:
        _write("/output")
    except OSError:
        _write("output")


if __name__ == "__main__":
    main()
