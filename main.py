#!/usr/bin/env python3
"""Landlord — a cat's name and why he's called that.

Entry for make.fun bounty
"Your Cat's Name and Why It's Called That: One Line"
(u-jackxyz72-your-cat-s-name-and-why-it-s-called-that-8294ccb0).

The program writes exactly one line of plain text to /output/entry.txt:
the cat's name plus the real reason behind it. No third-party imports:
the grading sandbox installs nothing, so this file uses only the
Python standard library.
"""

import os

# The line. One name, one habit, one stroke: the cat is a landlord
# because every morning at 5 a.m. sharp he collects his rent in
# headbutts. Short, honest, specific — it paints this exact cat,
# not a generic one, and it lands in five seconds.
LINE = "Landlord \u2014 he collects his rent in headbutts at 5 a.m. sharp."


def main() -> None:
    # Self-check against the bounty gate before writing: one line of
    # UTF-8 text, 1 to 280 characters, not only white space.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    assert LINE.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
