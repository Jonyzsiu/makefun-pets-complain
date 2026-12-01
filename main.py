#!/usr/bin/env python3
"""Pets Complain: One Line, One Laugh.

Writes a single one-line complaint, in a cat's voice, to /output/entry.txt.
Deterministic: the same bytes on every run, no randomness, no network, no input.
"""

import os
import sys

LINE = "I knocked your glass off the table and you gasped like I hadn't been warning you about gravity for years."

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the sealed gate before writing: UTF-8 text, 1-140 chars,
    not only whitespace, and a single line with no setup to carry it."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 140:
        raise ValueError(f"entry is {len(text)} chars, over the 140-char gate")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    text = LINE.strip()
    validate(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    # Re-read and re-check what actually landed on disk.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read().strip()
    validate(written)
    if written != text:
        raise ValueError("written entry differs from the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
