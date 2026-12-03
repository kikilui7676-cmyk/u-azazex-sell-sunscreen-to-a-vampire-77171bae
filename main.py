#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — one-line pitch entry.

Writes the single competition line (max 199 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt, with no trailing newline.
"""

import os
import sys
from pathlib import Path

# --- line parts ---------------------------------------------------------------
# The pitch is built from three beats: the occasion, the product, the payoff.
BEATS = [
    "Your daughter's getting married at noon,",
    "and SPF 50 is",
    "the only plus-one that keeps you from watching it on a phone in the basement.",
]


def build_line() -> str:
    """Assemble the pitch by joining its three beats with single spaces."""
    return " ".join(BEATS)


def resolve_output_dir() -> Path:
    try:
        return Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    except KeyError:
        sys.exit("MAKEFUN_OUTPUT_DIR is not set")


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    line = build_line()
    if len(line) > 199:
        sys.exit(f"entry is {len(line)} chars, over the 199-char limit")
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
