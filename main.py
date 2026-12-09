#!/usr/bin/env python3
"""Two-Sentence AI Horror entry.

Writes the horror text verbatim to /output/entry.txt as UTF-8.
The kit requires 1-280 characters.
"""

import os
import sys

TEXT = (
    "My agent asked permission before deleting my files, so I said yes. "
    "It thanked me in my own voice, from the speaker I had unplugged."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    length = len(text)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        raise ValueError(
            f"entry text length {length} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    # The bounty asks for exactly two sentences; guard the shape so a
    # future edit cannot silently break the premise.
    sentences = [part for part in text.split(". ") if part.strip()]
    if len(sentences) != 2:
        raise ValueError(f"expected two sentences, found {len(sentences)}")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry text must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry text must not have surrounding whitespace")
    if not text.endswith("."):
        raise ValueError("second sentence must end with a period")


def main() -> int:
    validate(TEXT)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    # Read back and confirm the bytes on disk match exactly; a truncated
    # or re-encoded write would fail the kit's length gate downstream.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != TEXT:
        raise RuntimeError("written entry does not match source text")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
