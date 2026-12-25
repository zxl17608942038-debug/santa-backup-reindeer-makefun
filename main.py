#!/usr/bin/env python3
"""Santa's Backup Reindeer: The One-Line Naming Contest - one-liner for the make.fun bounty.

Greg, Blitzen's understudy: no antlers, one headlamp, union card, weather clause.
"""
import os
from pathlib import Path

LINE = "Meet Greg, Blitzen's understudy: no antlers, one headlamp, and a union card that says he only flies when the weather is emotionally manageable."
LIMIT = 160


def emit() -> str:
    assert 1 <= len(LINE) <= LIMIT, len(LINE)
    assert "\n" not in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(emit())
