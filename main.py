#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry program.

Writes one pitch line (170 chars, gate 1-200) to /output/entry.txt.
Deterministic: no input, no randomness, no network, stdlib only.
Tie-break note: on an exact win-rate tie the smaller text wins, so the line
is kept well under the 200 cap (170 chars) on purpose.
"""

import os

LINE = (
    "Introducing the ChronoYesterday: a wall clock that always shows "
    "yesterday's time \u2014 perfectly accurate, twenty-four hours late "
    "\u2014 so you're never wrong, just never on time."
)


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars, want 1-200"
    assert text.strip(), "gate: entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
