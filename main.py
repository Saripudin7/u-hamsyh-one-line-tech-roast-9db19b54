#!/usr/bin/env python3
"""One-Line Tech Roast -- make.fun entry.

Writes a single-line roast of AI to /output/entry.txt.

The program is fully deterministic: the entry text is a fixed constant,
so every run produces byte-identical output.
"""

import os

ENTRY = "ChatGPT apologized for the wrong answer, then gave it again with a citation."

OUTPUT_PATH = "/output/entry.txt"

MAX_CHARS = 160


def validate_entry(text):
    """Check the entry against the competition gate (1-160 chars, one line)."""
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry length %d outside 1..%d" % (len(text), MAX_CHARS))


def main():
    validate_entry(ENTRY)
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
