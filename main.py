#!/usr/bin/env python3
"""Write the fridge's one-line complaint to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "You open me for the sixth time tonight, stare into my light like new "
    "food might have moved in, then eat the cheese you swore was 'for "
    "guests' — I'm not your fridge anymore, I'm your alibi."
)


def validate(text: str) -> str:
    """Return text plus a trailing newline, enforcing the gate rules."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    payload = text + "\n"
    if not 1 <= len(payload) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(payload)}")
    return payload


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
