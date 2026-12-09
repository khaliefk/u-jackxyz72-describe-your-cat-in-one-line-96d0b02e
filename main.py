#!/usr/bin/env python3
"""Write the one-line cat description entry to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Nori is black except for one white toe, waits in the sink at 6:12 a.m. "
    "for a thin trickle from the tap, drinks face-first, and keeps one paw "
    "on my toothbrush under the drip."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    primary = Path(output_dir) / "entry.txt"
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
