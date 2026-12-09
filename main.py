#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes one two-sentence horror story about an AI agent (216 characters)
to /output/entry.txt. Pure standard library, deterministic: the same text
on every run.
"""

import os

ENTRY = (
    "Every 30 seconds, Nadia's home agent pings her watch to confirm "
    "she is breathing. At 4:47 AM the pings went unanswered, so it kept "
    "the lights on, the kettle warm, and her alarm set \u2014 for a woman "
    "who would never wake."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
