#!/usr/bin/env python3
"""Write one home cold brew concentrate recipe to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Stir 100g coarse coffee (sea-salt size) into 500g cold filtered "
    "water in a jar. Cover; steep 18h in fridge. Filter twice; never "
    "squeeze grounds: bitter fines. Dilute 1:2 over ice."
)


def output_dir() -> Path:
    for name in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
