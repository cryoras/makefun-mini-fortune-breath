#!/usr/bin/env python3
"""Write a single fortune for make.fun's Fortune in One Breath mini.

The entry is fixed, needs only Python's standard library, and never uses
the network. Output goes to MAKEFUN_OUTPUT_DIR, or /output by default.
"""

import os
from pathlib import Path
import sys


ENTRY = "Let the feed refresh; a seed is allowed to look unchanged for a while."
MAX_CHARACTERS = 80


def validate(text: str) -> None:
    """Check the length gate and the simple sentence form used by this entry."""
    if not 1 <= len(text) <= MAX_CHARACTERS:
        raise ValueError(f"the fortune must contain 1-{MAX_CHARACTERS} characters")
    if not text.strip():
        raise ValueError("the fortune must contain visible text")
    if text != text.strip() or any(character in text for character in "\r\n\u2028\u2029"):
        raise ValueError("the fortune must occupy one line with no edge whitespace")
    if text[-1] not in ".!?" or sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("use one sentence with exactly one final sentence mark")


def main() -> int:
    validate(ENTRY)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload or written.decode("utf-8") != ENTRY:
        raise ValueError("the saved fortune did not survive its round-trip check")
    print(f"Saved {len(ENTRY)} characters to {target}")
    return 0


if __name__ == "__main__":
    try:
        exit_code = main()
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Unable to save the fortune: {error}", file=sys.stderr)
        exit_code = 1
    raise SystemExit(exit_code)
