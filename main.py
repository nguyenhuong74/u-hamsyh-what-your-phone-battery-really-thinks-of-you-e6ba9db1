#!/usr/bin/env python3
"""Write one deadpan line from a phone battery at 3%."""

import os

LINE = (
    "I'm at 3% after watching you save productivity videos all day. "
    "I'll die before you start one."
)


def validate(text):
    """Enforce the competition limits: one line, <=200 chars, <=25 words."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    words = text.split()
    if not 1 <= len(words) <= 25:
        raise ValueError("entry must be between 1 and 25 words")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    return text


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
