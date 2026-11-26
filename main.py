#!/usr/bin/env python3
"""Funniest Lost Sock Status Update — entry program.

Reads the one-line status update from entry.txt (shipped in this repo)
and writes it unchanged to /output/entry.txt, where the judge reads it.
The line is a lost sock reporting from a magician's sleeve: the rabbit
got the applause, the sock got the trapdoor. The entry is exactly one
line, 92 characters, inside the 120-character limit.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        line = f.read().strip()
    assert 1 <= len(line) <= 120, f"line must be 1-120 chars, got {len(line)}"
    assert "\n" not in line, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
