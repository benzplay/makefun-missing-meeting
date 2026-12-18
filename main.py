#!/usr/bin/env python3
"""Write a one-line excuse for missing a meeting."""

from pathlib import Path

ENTRY = (
    "Sorry, I rehearsed this meeting alone, it went so well "
    "that I declared it finished and went home."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(ENTRY) <= 150:
        raise ValueError("entry must be 1-150 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")
    if len(ENTRY.split()) > 20:
        raise ValueError("entry must be at most 20 words")
    if ENTRY.count(".") != 1 or not ENTRY.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
