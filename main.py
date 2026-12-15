#!/usr/bin/env python3
"""Entry for The 5 A.M. Alarm Clock Text-Off.

The job is small on purpose: put one alarm-clock text into entry.txt.
The line survived a 40-candidate tournament recorded in CANDIDATES.md,
so this script only has to deliver it exactly as chosen.
"""

import sys
from pathlib import Path

# The winning text, character for character. Do not tidy it up here;
# any change would make this a different entry than the one judged.
ALARM_TEXT = "Wake up. I have read your search history from 1:47 a.m. We need to talk after coffee."


def check_shape(text):
    """Reject anything that is not a single finished line."""
    assert 1 <= len(text) <= 140, "the entry must run 1-140 characters"
    if not text.strip():
        raise ValueError("the entry came out blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the entry must stay on one line")
    if not text.endswith("."):
        raise ValueError("the entry has to close with a period")


def output_folder(argv):
    """Use the folder given on the command line, else /output."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path("/output")


def main(argv=None):
    argv = sys.argv if argv is None else argv
    check_shape(ALARM_TEXT)

    folder = output_folder(argv)
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ALARM_TEXT + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
