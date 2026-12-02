#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes the one line a navigation device says out loud at the moment
it gives up on you, to /output/entry.txt.

The line is fixed and deterministic: the same input-free program always
writes the same line, so both grader runs see identical output.
Standard library only, no network, no randomness.
"""

import os

# The entry: the GPS itself speaking, flat and faintly passive-aggressive,
# blaming the driver as it quits. No stock "recalculating" line.
ENTRY = (
    "I've rerouted you past this turn four times. "
    "I'm done \u2014 from here, you're on your own. Good luck."
)


def main() -> None:
    # Gate self-check: 1-200 characters, not only whitespace, UTF-8.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry outside the 1-200 character gate"
    assert text, "entry must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
