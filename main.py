#!/usr/bin/env python3
"""What the Elevator Would Say — one line in the elevator's own voice (make.fun entry).

Writes the entry text to /output/entry.txt (exactly 86 characters, no
trailing newline).
"""

import os

ENTRY = "I skip floor 9 for you. For the guy on 4, I stop at every floor. He knows what he did."
OUT_PATH = "/output/entry.txt"


def validate_entry(text):
    """Entry must be a non-blank string of 1-120 characters."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1-120 characters")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if not text.startswith("I skip floor"):
        raise ValueError("entry must start with the elevator's opening beat")
    return text


def main():
    validate_entry(ENTRY)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    with open(OUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry does not match validated entry")


if __name__ == "__main__":
    main()
