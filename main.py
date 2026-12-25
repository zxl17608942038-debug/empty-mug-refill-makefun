#!/usr/bin/env python3
"""Empty Mug, 3 PM: The Refill Text - one-liner for the make.fun bounty.

The mug texts at 3 PM: empty mug, zombie typing, coffee machine whispering its name.
"""
import os
from pathlib import Path

LINE = "3 PM. I'm empty, you're typing like a zombie, and the coffee machine just whispered my name. Refill me before we both file for unemployment."
LIMIT = 158


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
