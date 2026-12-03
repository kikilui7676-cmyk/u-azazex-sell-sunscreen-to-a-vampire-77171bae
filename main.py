"""Sell Sunscreen to a Vampire — make.fun entry.

Writes a single sales line (<=199 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line sells SPF 50 to a vampire by naming the one daylight event no
vampire can attend without it: his daughter's daytime wedding.
"""

import os

ENTRY = (
    "Your daughter's getting married at noon, and SPF 50 is the only "
    "plus-one that keeps you from watching it on a phone in the basement."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
