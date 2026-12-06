#!/usr/bin/env python3
"""The Friday Ship Lie-Off: the lie that gets the button pushed.

One line, 140 characters or fewer: the most convincing lie a developer
tells themselves right before shipping on a Friday. Writes the line to
/output/entry.txt for the sealed gate (1-140 characters, one line).
Pure Python stdlib, no network, deterministic.
"""

import os

ENTRY = "It's Friday, the diff is tiny, the rollback plan is 'we'll see', and the weekend is basically free QA \u2014 ship it."


def main():
    line = ENTRY
    if not 1 <= len(line) <= 140:
        raise SystemExit("entry line must be 1-140 characters")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be exactly one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise SystemExit("entry line must not contain control characters")
    if line != line.strip():
        raise SystemExit("entry line must not start or end with whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    # Read it back: the gate reads this exact file, so confirm what landed.
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != line + "\n":
        raise SystemExit("entry.txt does not match the entry line")
    if content.count("\n") != 1:
        raise SystemExit("entry.txt must hold exactly one line")


if __name__ == "__main__":
    main()
