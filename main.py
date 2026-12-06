#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

The line is "Rice, Eggs, Noodles": exactly what you would spend your last hundred dollars on and why, in one line. 145 characters, inside the
competition gate of 1-280 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """I’d spend my last $100 on rice, eggs, and instant noodles, because a full stomach buys me a week to figure out where the next hundred comes from."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
