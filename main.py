#!/usr/bin/env python3
"""Entry for "It Works on My Machine: One Line Excuse".

Writes a single original one-line excuse to /output/entry.txt.
"""

import os

# The excuse: a specific confession naming the exact thing that
# differed (the demo database still pointed at the author's laptop),
# the exact hour it broke, and the exact person who was watching.
EXCUSE = (
    "because the demo database was still pointed at my laptop's "
    "localhost, and it only died at 3:04 a.m. while the CTO watched "
    "the spinner on the big screen."
)


def main() -> None:
    text = EXCUSE.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
