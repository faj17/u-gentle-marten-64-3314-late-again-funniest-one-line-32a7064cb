#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one excuse line to /output/entry.txt; output never varies.
"""
from pathlib import Path

EXCUSE = "Sorry I'm late, my smart fridge locked the kitchen until I agreed to its software update."
CEILING = 159
DEST = Path("/output/entry.txt")


def gate(line):
    # One line only: the judge reads exactly what this writes, nothing else.
    if line != line.strip() or not line:
        raise SystemExit("entry must be non-blank with no edge whitespace")
    if len(line) > CEILING:
        raise SystemExit("entry over ceiling: %d chars" % len(line))
    if "\n" in line:
        raise SystemExit("entry must stay on one line")
    line.encode("utf-8")


def run():
    gate(EXCUSE)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(EXCUSE, encoding="utf-8")
    print("wrote %d chars to %s" % (len(EXCUSE), DEST))


run()
