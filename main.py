#!/usr/bin/env python3
"""Emit the instant noodles' one-line Yelp review as entry.txt.

The review is a single line of at most 199 characters. It is written with
plain open() and chmod 0o644 so the scorer, running as another user, can
always read it.
"""

import os
import sys

ENTRY = (
    "One star: third packet this week, boiled at 2:07 a.m. in the unwashed "
    "mug, assignment due at nine still blank. Congrats \u2014 I'm the only "
    "deadline you've beaten all week. See you Thursday."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry length {len(text)} outside 1..199")
    return text


def output_dirs():
    dirs = ["/output"]
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value and value not in dirs:
            dirs.append(value)
    return dirs


def write_entry(directory, payload):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(payload)
    os.chmod(path, 0o644)
    return path


def main():
    payload = validate(ENTRY) + "\n"
    written = [write_entry(d, payload) for d in output_dirs()]
    print(f"wrote {len(ENTRY)} chars to {', '.join(written)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
