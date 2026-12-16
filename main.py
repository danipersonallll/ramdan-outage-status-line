#!/usr/bin/env python3
"""One calm status line for the 3 A.M. outage page.

Steady first, funny second: aware, on it, coffee made, and a
concrete promise about when the next update lands.
"""

import os

STATUS = (
    "We're aware, we're on it, and the coffee is already made. "
    "Service returns shortly; updates every 15 minutes until it does."
)
LIMIT = 140


def post() -> None:
    """Publish the line to entry.txt, inside the 140-char gate."""
    if len(STATUS) > LIMIT:
        raise ValueError(f"status line {len(STATUS)} chars, limit {LIMIT}")
    # The grader names the folder; fall back to the house default.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(STATUS + "\n")


if __name__ == "__main__":
    post()
