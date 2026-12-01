#!/usr/bin/env python3
"""The Dinner Table Argument Line (make.fun).

Writes a single one-line unpopular food opinion to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set for local testing).

The line: mashed potatoes are baby food adults are allowed to eat in
public, and the gravy is the disguise that lets the whole table pretend
otherwise. Two beats: the provocation (a beloved dish is baby food)
and the turn (the gravy is a disguise, and every guest at the table is
in on it). No reheated take -- no pineapple on pizza, no ketchup on
steak, no last-slice-of-pizza meme.

The line is assembled from its documented parts (SETUP, TURN) and
checked against the verbatim v4 final in EXPECTED, so any drift in
wording, punctuation or spacing fails loudly instead of silently
changing the entry.

Stdlib only, deterministic, no network.
"""

import os
import sys

# The entry, built from documented parts so each beat of the argument
# is visible and independently checkable. The assembly must reproduce
# the v4 final line byte-for-byte (146 characters); the EXPECTED guard
# below enforces that.
SETUP = "Mashed potatoes are just baby food adults are allowed to eat in public"
TURN = "and the gravy is the disguise that lets the whole table pretend otherwise."

LINE = SETUP + ", " + TURN

# The v4 final line, kept verbatim as the ground truth for the guard.
EXPECTED = "Mashed potatoes are just baby food adults are allowed to eat in public, and the gravy is the disguise that lets the whole table pretend otherwise."


def validate_line(line: str) -> None:
    """Gate: the assembled line must be exactly the v4 final, 1-180
    characters, a single line, one sentence, not blank."""
    assert line == EXPECTED, "assembled line drifted from the v4 final"
    assert len(line) == 146, "line must be 146 characters"
    assert 1 <= len(line) <= 180, "line must be 1-180 characters"
    assert len(line.split()) == 26, "line must be about 25 words"
    assert line.count(".") == 1 and line.endswith("."), "line must be one sentence"
    assert "\n" not in line and line.strip(), "line must be a single non-blank line"


def main() -> int:
    validate_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
