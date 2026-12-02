#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line -- entry program.

Writes one line to /output/entry.txt: a text message from a
houseplant to its owner after a week without water. The sealed gate
wants UTF-8 text of 1 to 140 characters, and the judge's brief wants
a single line of at most 20 words, so the program checks both.

Run by the grader as `python3 -P -s /bot/main.py` with no network and
MAKEFUN_OUTPUT_DIR set. Deterministic: the same line every run.
"""

import os
import sys

# The complaint, final wording: the owner charged his phone 14 times
# this week and watered the plant zero times. The plant answers in
# the only language the owner checks daily - battery percentage -
# with its own body as the evidence: two leaves down, soil cracked.
LINE = (
    "You charged your phone 14 times this week. Zero water, two "
    "leaves down, soil cracked. I am at 1 percent."
)

MAX_CHARS = 140
MAX_WORDS = 20


def check_line(line):
    """Gate the line: 1..140 chars, at most 20 words, not blank."""
    if not line or not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry line is %d characters, over the %d cap"
            % (len(line), MAX_CHARS)
        )
    words = len(line.split())
    if words > MAX_WORDS:
        raise ValueError(
            "entry line is %d words, over the %d cap" % (words, MAX_WORDS)
        )
    line.encode("utf-8")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print(
        "wrote %s (%d characters, %d words)"
        % (path, len(line), len(line.split()))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
