#!/usr/bin/env python3
"""The Office One-Liner Open — entry program.

Writes exactly one office joke (one line) to /output/entry.txt.
Deterministic, offline, stdlib-only: no randomness, no network,
no timestamps, no paths in the output. The joke was chosen from
eight candidates by a five-pattern screen (reversal on the final
beat is mandatory) and a head-to-head mock-jury comparison in
both orders; it won on aggregate margin.
"""

import os

ENTRY = (
    "My boss tracks my keystrokes to make sure I'm working, so I wrote "
    "a script that types 'I'm working' 400 times a minute \u2014 and got "
    "Employee of the Month."
)


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters, one line, not blank.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, "entry length outside 1-280 chars"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
