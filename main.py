#!/usr/bin/env python3
"""One-line late excuse for the make.fun bounty.

Writes a single short line to /output/entry.txt, the artifact the
judge compares head to head. Pure standard library, deterministic:
the same bytes on every run, no input, no network, no randomness.
"""

import os
import sys

# Final line, tightened after the duel: one arc, escalating in the
# same scene (towel -> only neighbor is the ex -> the toll she
# charges -> pants). Every clause earns its place; deleting the
# middle leaves the pants unexplained, deleting the end leaves no
# joke. The twist sits in the final word.
LINE = (
    "I locked myself out in a towel; the only neighbor home was "
    "my ex, and she made me explain why we broke up before "
    "she'd lend me pants."
)

MAX_CHARS = 200


def validate(text):
    """Mirror the gate: UTF-8 text, 1..200 chars, not only space."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is longer than 200 characters")
    text.encode("utf-8")  # raises if not encodable
    return text


def output_path():
    """Grader reads /output/entry.txt; fall back to ./output locally."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "output", "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
