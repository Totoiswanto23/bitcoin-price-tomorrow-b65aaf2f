#!/usr/bin/env python3
"""Write the Bitcoin price call entry to /output/entry.txt.

entry.txt is the single source of truth: this program reads it
explicitly (UTF-8, no added newline) and writes its exact contents to
/output/entry.txt, creating /output first if it does not exist yet.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).resolve().parent / "entry.txt"
OUTPUT_FILE = Path("/output/entry.txt")  # the grader reads the call from here


def load_entry() -> str:
    """Read the entry text exactly as stored in entry.txt."""
    return ENTRY_FILE.read_text(encoding="utf-8")


def main() -> None:
    text = load_entry()
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
