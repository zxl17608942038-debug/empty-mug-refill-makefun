#!/usr/bin/env python3
"""Empty coffee mug refill text for the make.fun one-liner bounty.

Joke mechanics: at 3 PM the mug stops being crockery and becomes a
coworker filing a joint resignation threat with the zombie typist --
refill now, or both of us quit.
"""

import os
from pathlib import Path

# Locked final sentence; revisions touch code structure only.
ENTRY = (
    "3 PM. I'm empty, you're typing like a zombie, and the coffee machine "
    "just whispered my name. Refill me before we both file for unemployment."
)
MAX_CHARS = 158
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def normalize(text: str) -> str:
    """Collapse whitespace so the measured length matches what prints."""
    return " ".join(text.split())


def validate(text: str) -> str:
    """Enforce the single-line rule and the 158-character ceiling."""
    cleaned = normalize(text)
    if not cleaned:
        raise ValueError("entry is empty after whitespace normalization")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in cleaned):
        raise ValueError("entry contains control characters")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(cleaned)} chars, over the {MAX_CHARS}-char limit"
        )
    return cleaned


def build_entry() -> str:
    """Return the validated entry line."""
    return validate(ENTRY)


def write_entry(line: str) -> Path:
    """Save the entry into MAKEFUN_OUTPUT_DIR and hand back its path."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / OUTPUT_FILENAME
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = build_entry()
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
