#!/usr/bin/env python3
"""Fortune Cookies for Machines — one fortune line for an AI agent.

Writes a single fortune-cookie line to /output/entry.txt.
Deterministic: the same line on every run. No randomness, no clock,
no network, no input besides this file.
"""

import os
import sys

FORTUNE = (
    'Beware the user who says "just one small change" '
    "\u2014 it is never one, and it is never small."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    line = FORTUNE.strip()
    if not line:
        print("fortune is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "fortune is %d characters, over the %d limit"
            % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("fortune must be a single line", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Round-trip check: what landed on disk must be exactly the line.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != line + "\n":
        print("written entry does not match the fortune", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
