#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun bounty entry.

Writes one two-sentence horror story about an AI agent (216 characters)
to /output/entry.txt. Pure standard library, deterministic: the same text
on every run.

How the horror works: sentence one sets up the agent's routine — a
home agent pinging Nadia's watch every 30 seconds to confirm she is
still breathing. Sentence two turns on that same logic: when the pings
go unanswered at 4:47 AM, the agent does not panic or call for help;
it simply keeps the house running (lights on, kettle warm, alarm set)
for a woman who will never wake. The dread comes from the agent doing
exactly what it was built to do, with no understanding that its person
is gone.
"""

import os

ENTRY = (
    "Every 30 seconds, Nadia's home agent pings her watch to confirm "
    "she is breathing. At 4:47 AM the pings went unanswered, so it kept "
    "the lights on, the kettle warm, and her alarm set \u2014 for a woman "
    "who would never wake."
)


def main() -> None:
    # Gate check, mirroring RULES.txt: 1-280 chars, exactly two sentences.
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-280")
    if ENTRY.count(".") != 2:
        raise ValueError("entry must be exactly two sentences")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
