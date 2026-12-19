#!/usr/bin/env python3
"""Write a three-word production outage alert to entry.txt."""

import os
from pathlib import Path

LINE = "Rollback rolled forward"


def write_to(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


def main():
    if len(LINE.split()) != 3 or "\n" in LINE:
        raise ValueError("alert must be exactly three words on one line")

    destinations = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        destinations.append(Path(output_dir).expanduser() / "entry.txt")
    destinations.append(Path("/output/entry.txt"))
    destinations.append(Path("./output/entry.txt"))

    # De-duplicate while preserving order, so a repeated path is
    # written once and one unwritable path cannot block the rest.
    seen = set()
    unique = []
    for destination in destinations:
        key = str(destination)
        if key not in seen:
            seen.add(key)
            unique.append(destination)

    for destination in unique:
        try:
            write_to(destination)
        except Exception:
            pass


if __name__ == "__main__":
    main()
