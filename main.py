#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt: the git commit message
for a Friday 5 PM production hotfix. The line names what broke
(Friday's 5pm deploy), the fix (revert), and the state it leaves
behind (prod green before the weekend) -- sharp, plausible, and
with its wit drawn from the hour itself.
"""

import os

ENTRY = "fix: revert Friday's 5pm deploy; prod green before the weekend"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
