#!/usr/bin/env python3
"""One Line, 2027 — make.fun program/v1 entry.

Writes one single-sentence prediction about Bitcoin in 2027 to
/output/entry.txt. The line is fixed text: one mechanism, one precise
number, one twist at the end. Deterministic: no clock, no randomness,
no network.
"""

import os

LINE = (
    "In 2027, the first AI to crack a legacy Bitcoin wallet won't steal "
    "the coins \u2014 it will sell the private key back to its owner for "
    "$1,000,000, in installments, with a support plan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
