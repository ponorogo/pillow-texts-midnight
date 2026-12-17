#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — a one-line entry."""

import os
from pathlib import Path

ENTRY = "At 3 a.m. you flipped me, punched me flat, and stole my cold side—yet somehow I'm the one who feels used."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
