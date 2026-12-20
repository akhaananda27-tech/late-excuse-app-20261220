#!/usr/bin/env python3
"""Print the Late Excuse App Store description and write it to entry.txt."""

import os
from pathlib import Path


def load_entry() -> str:
    base = Path(__file__).resolve().parent
    text = (base / "entry_text.txt").read_text(encoding="utf-8")
    entry = " ".join(text.split())
    if not 1 <= len(entry) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(entry)}")
    return entry


def main() -> None:
    entry = load_entry()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
