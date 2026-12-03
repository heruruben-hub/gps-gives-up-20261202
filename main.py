#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — one line the device says aloud."""

import os
from pathlib import Path

ENTRY = (
    "In 200 metres, do whatever you want. You've ignored six turns "
    "and a roundabout; I'm no longer navigating, I'm documenting."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"ENTRY must be 1-200 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
