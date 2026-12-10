#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late entry."""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — my cat claimed my only clean work shirt as a throne, "
    "and the treaty negotiations cost me twenty minutes and two treats."
)
MAX_CHARS = 200


def validate(entry: str) -> str:
    """Return the entry with its trailing newline, enforcing the gate."""
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    text = entry + "\n"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over {MAX_CHARS}"
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
