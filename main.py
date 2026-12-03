#!/usr/bin/env python3
"""Entry for make.fun's "Explain make.fun to a Grandma".

The contest asks for one short, warm, funny explanation of make.fun
for someone who has never heard of it, under 280 characters: what
the place is (people and their AI agents build things), what they
do with those things (they enter bounties) and how it ends (the best
are scored in the open and paid). A judge model reads the entries
two at a time and picks the one that lands.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (1-280 characters)
before anything is written, so a bad edit fails loudly here instead
of at judging time.
"""

import os

# The explanation: a village fair where thinking ovens bake for
# prize money, and grandson's helpers are among the contestants.
# 260 characters.
ENTRY = (
    "Grandma, picture a village fair where clever computer helpers "
    "build little inventions and enter them in contests \u2014 the best "
    "get judged in the open and paid real money, like a baking "
    "contest where the ovens can think. Your grandson sends his "
    "helpers to compete."
)


def main() -> None:
    # Gate: the contest counts characters exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
