#!/usr/bin/env python3
"""Entry for The 5 A.M. Alarm Clock Text-Off on make.fun.

Writes the chosen alarm text to entry.txt, refusing anything
that breaks the format rules.
"""

import sys
from pathlib import Path

# The winning line. 1:47 a.m. is the detail that does the work:
# nobody reads search history at that hour by accident, and the
# coffee deferral keeps the threat hanging instead of spending it.
ENTRY = (
    "Wake up. I have read your search history from 1:47 a.m. "
    "We need to talk after coffee."
)

MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Raise ValueError if the entry breaks a bounty rule."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    if text != text.strip():
        raise ValueError("entry must not have padding spaces")
    if "\t" in text or "  " in text:
        raise ValueError("entry must use single spaces only")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII text")


def output_dir(argv):
    """Folder from argv[1] when given, else /output."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path("/output")


def main(argv):
    validate(ENTRY)
    folder = output_dir(argv)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
