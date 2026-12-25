#!/usr/bin/env python3
"""Empty-mug refill text one-liner for the make.fun bounty.

Revision: at 3 PM the mug files a joint resignation threat with the
zombie typist unless coffee arrives immediately.
"""
import os
from pathlib import Path

ENTRY = (
    "3 PM. I'm empty, you're typing like a zombie, and the coffee machine "
    "just whispered my name. Refill me before we both file for unemployment."
)
MAX_CHARS = 158


def validate(text: str) -> str:
    cleaned = " ".join(text.split())
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry length {len(cleaned)} outside 1..{MAX_CHARS}")
    return cleaned


def main() -> None:
    line = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
