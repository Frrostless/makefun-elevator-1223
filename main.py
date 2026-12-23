#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for
Stopping Between Floors.

This small program carries a single line spoken by an elevator
that has stopped between floors and must explain itself. The
whole entry is the one line stored in the LINE constant below:
the elevator reads its own capacity plate back to nine
passengers in an eight-person car, the ninth claiming to be
just holding the door, and parks between floors until someone
does the maths.

When executed, the program validates that the line really is a
single line of at most 160 characters, writes it to entry.txt
inside the output directory named by the MAKEFUN_OUTPUT_DIR
environment variable (falling back to /output), and prints it
to stdout so a human running it locally can see the result
immediately.
Version 3 keeps the capacity-count excuse.
"""

import os
import sys
from pathlib import Path


LINE = "Capacity is 8 people or 630 kilos; you're 9 people pretending the ninth is 'just holding the door,' so I'm parked until someone does the maths."


def validate(text: str) -> str:
    """Return text unchanged if it is a valid elevator excuse.

    A valid entry is exactly one line (no newline characters)
    whose length is between 1 and 160 characters inclusive.
    Anything else raises ValueError with a short explanation.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1..160 characters")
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
