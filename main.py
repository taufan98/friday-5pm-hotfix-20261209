#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt: the git commit message
for a Friday 5 PM production hotfix. The line names what broke
(Friday's 5pm deploy), the fix (revert), and the state it leaves
behind (prod green before the weekend) -- sharp, plausible, and
with its wit drawn from the hour itself.

The comic beat is the timing, not a pun: a bad deploy at 5 PM on a
Friday gets rolled back so production is green before the weekend.
"""

import os

# Named parts, joined once: the action, what broke, the state it leaves.
ACTION = "fix: revert"
TARGET = "Friday's 5pm deploy"
OUTCOME = "prod green before the weekend"

ENTRY = f"{ACTION} {TARGET}; {OUTCOME}"

# The kit gate: /output/entry.txt must be 1-100 UTF-8 chars, one line.
MAX_CHARS = 100


def build_entry() -> str:
    """Assemble the line and validate it against the kit gate."""
    entry = ENTRY
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    return entry


def main() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
