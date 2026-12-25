#!/usr/bin/env python3
"""Santa's backup reindeer naming one-liner for the make.fun bounty.

Revision: Greg the understudy has no antlers, one headlamp, and a
union weather clause with feelings.
"""
import os
from pathlib import Path

ENTRY = (
    "Meet Greg, Blitzen's understudy: no antlers, one headlamp, and a union "
    "card that says he only flies when the weather is emotionally manageable."
)
MAX_CHARS = 160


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
