#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — make.fun entry.

Writes one horror story for developers, in a single sentence of no
more than 200 characters, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "The restore of the production database took only four seconds, "
    "and that was how I learned last night's backup was empty."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
