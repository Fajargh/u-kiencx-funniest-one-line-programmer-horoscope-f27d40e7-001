#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single line -- a horoscope for a programmer, under 160
characters -- to /output/entry.txt.

The line keeps a real horoscope voice (Venus, a forecast for the week
ahead, second person) until the last few words, when it turns on a
truth every developer recognises: a comment-free PR approval is so
rare that the senior assumes someone else wrote it. No stock
programmer jokes (no "works on my machine", no 404, no coffee, no
turn-it-off-and-on) and no worn horoscope phrasing.
"""

import os

ENTRY = (
    "Venus blesses your code review this week: a senior will approve "
    "your PR with no comments, then ask who wrote it for you."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate guard: the entry must be a single non-empty line of 1-159 chars.
    assert 1 <= len(text) <= 159, f"entry length {len(text)} out of range"
    assert "\n" not in text and text == text.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
