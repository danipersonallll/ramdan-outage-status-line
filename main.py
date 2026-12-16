#!/usr/bin/env python3
"""The 3 A.M. Outage Status Page: One Calm Line.

Writes the entry text to entry.txt in the output directory.
"""

import os
from pathlib import Path

TEXT = "We're aware, we're on it, and the coffee is already made. Service returns shortly; updates every 15 minutes until it does."

MAX_CHARS = 140


def check(text: str) -> str:
    """Hold the text to the contest gate before writing anything."""
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text too long: {len(text)} > {MAX_CHARS} chars")
    return text


def main() -> None:
    text = check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
