#!/usr/bin/env python3
"""What the Elevator Would Say — one line in the elevator's own voice (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 86 characters, no
trailing newline).
"""

import os

ENTRY = "I skip floor 9 for you. For the guy on 4, I stop at every floor. He knows what he did."
OUT_PATH = "/output/entry.txt"


def main():
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
