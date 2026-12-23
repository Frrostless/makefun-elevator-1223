#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors.

This small program carries a single line spoken by an elevator
that has stopped between floors and must explain itself. The
whole entry is the one line stored in the LINE constant below:
the elevator settles a score with the man in 4B, who kicked its
door on Tuesday and logged it as moody, by stopping between 4
and 5 so he can read his own handwriting back.

When executed, the program validates that the line really is a
single line of at most 160 characters, writes it to entry.txt
inside the output directory named by the MAKEFUN_OUTPUT_DIR
environment variable (falling back to /output), and prints it
to stdout so a human running it locally can see the result
immediately.
Version 5 keeps the maintenance-log revenge excuse and
tightens validation (no padded whitespace, sentence ending).
"""

import os
import sys
from pathlib import Path


LINE = "The man in 4B kicked my door Tuesday and logged me as 'moody,' so today I stopped between 4 and 5 to let him read his own handwriting back."


def validate(text: str) -> str:
    """Return text unchanged if it is a valid elevator excuse.

    A valid entry is exactly one line (no newline characters)
    whose length is between 1 and 160 characters inclusive,
    with no leading or trailing whitespace, ending in sentence
    punctuation (. ! or ?). Anything else raises ValueError
    with a short explanation.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1..160 characters")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    return text


def output_path() -> Path:
    """Resolve where entry.txt should be written."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> int:
    """Validate LINE, persist it, and echo it to stdout."""
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
