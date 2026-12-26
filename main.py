#!/usr/bin/env python3
"""Tape one impeccably polite note above the shared coffee pot.

The sting is the technicality: two drops let the culprit claim the pot
was never emptied, while nobody else gets a cup. Gratitude does the
accusing, and the closing verdict applauds the sharing that never was.
"""

import os

ENTRY = (
    "Thanks for the generous two drops — enough to call the pot "
    "'not empty,' never enough to keep the rest of us awake. "
    "A masterclass in sharing."
)


def validate(text):
    """Enforce the gate: 1-180 characters, one line, real UTF-8 text."""
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be between 1 and 180 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    # Reject tabs, other C0 controls, DEL, and Unicode line/paragraph
    # separators too: some renderers treat them as breaks even though
    # they are not "\n", which would quietly break the one-line gate.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F or ch in "\u2028\u2029" for ch in text):
        raise ValueError("entry must not contain control or line-separator characters")
    if text != text.strip():
        raise ValueError("entry must not carry padding spaces")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip as UTF-8")
    return True


def main():
    validate(ENTRY)
    payload = ENTRY + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(payload)


if __name__ == "__main__":
    main()
