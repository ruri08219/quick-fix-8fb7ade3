#!/usr/bin/env python3
"""Quick Fix, Three Days Later — make.fun entry.

Writes one short status line — an AI agent reporting that its quick
fix became a three-day rewrite — to /output/entry.txt (1-280
characters, UTF-8).
"""

import os
import sys

ENTRY = "Quick fix shipped: the address form finally accepts 'Apt 4B'! Three days and a new validator later, it also accepts 'behind the couch' — courier en route."


def main():
    # Gate guard: the competition accepts 1-280 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 280, "entry length out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
