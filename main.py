#!/usr/bin/env python3
"""One-line Yelp review spoken by a pack of instant noodles.

The entry is a single fixed line: a one-star review from inside the
packet, boiled at 2:07 a.m. for the third time this week, landing on
the turn that the packet is the only deadline its owner has beaten.
It is written verbatim to the grader's output file, so every run
produces byte-identical output.
"""

import os

LINE = (
    "One star: third packet this week, boiled at 2:07 a.m. in the "
    "unwashed mug, assignment due at nine still blank. Congrats — "
    "I'm the only deadline you've beaten all week. See you Thursday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
