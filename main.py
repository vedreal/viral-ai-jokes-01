#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original one-line joke to /output/entry.txt.
The joke was drafted and scored against the judge rubric in candidates.md
(winner: Candidate A, 23/25).
"""

import os

JOKE = (
    "I asked an AI to roast me, and it said, 'I would, but your search "
    "history already did a better job.'"
)


def main() -> None:
    # Gate guard: the entry must be one line, 1-280 UTF-8 characters.
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is exactly the joke, nothing else.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
