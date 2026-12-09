#!/usr/bin/env python3
"""Friday 5 PM hotfix: the sharpest one-line commit message.

Writes exactly one line to /output/entry.txt: the git commit message you
would send for a Friday 5 PM production hotfix. The line names one concrete
breakage (Friday's late deploy sent checkout to staging) and the fix (the
typo), in as few hard words as possible.

Deterministic: no clock, no randomness, no network. Stdlib only.
"""

import os

ENTRY = "Fix the typo that sent Friday's checkout to staging at 4:58 PM"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
