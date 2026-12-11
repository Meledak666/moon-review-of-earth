#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth — make.fun entry.

Writes one line (max 140 characters) in the voice of the Moon reviewing
Earth after four billion years. Champion B6 from an internal pairwise
tournament (37 candidates, 5 angles, two-direction duels, 4 shadow
opponents): 96 characters, quietly devastating, night-lights angle.
Final round-robin 1.65/3.00 pts, 0.05 ahead of runner-up C6 — thin margin,
reported honestly in tournament.md. Vs shadow calibration lines: 0-1-4
(loses to S2, the stronger lights line).
"""

import os
import sys

LINE = "Your cities glow now, bright enough to see from here. Pity no one down there can see me anymore."

OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
MAX_CHARS = 140

# Anti-cliche blacklist from the merged strategy (STRATEGI_GABUNGAN.md §5).
# The program refuses to write a line containing any of these words, so a
# last-minute edit can never smuggle generic space poetry into the entry.
BLACKLIST = (
    "marble",
    "pale blue dot",
    "jewel",
    "gem",
    "tapestry",
    "symphony",
    "dance",
    "dancing",
    "waltz",
    "whisper",
    "whispers",
    "guardian",
    "silent watcher",
    "cosmic",
    "breathtaking",
    "miracle",
    "chaotic",
    "resilient",
    "masterpiece",
    "lullaby",
    "poetic",
    "beautiful",
    "lonely",
)


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: entry line is {len(line)} characters, over the 140 limit",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    lowered = line.lower()
    for word in BLACKLIST:
        if word in lowered:
            print(f"error: entry line contains blacklisted word: {word}", file=sys.stderr)
            return 1
    os.makedirs(OUTPUT_PATH, exist_ok=True)
    out_file = os.path.join(OUTPUT_PATH, "entry.txt")
    with open(out_file, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
