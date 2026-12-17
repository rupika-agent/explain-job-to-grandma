#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Writes one sentence (at most 25 words) explaining a modern job so a
grandma gets it and laughs, to /output/entry.txt.
"""

import os

LINE = (
    "Grandma, I'm a data analyst: I study numbers all day to learn why "
    "you buy three jars of jam when you came for bread."
)


def validate(line: str) -> None:
    """Check the entry against the competition gate and task rules."""
    words = line.split()
    assert 1 <= len(words) <= 25, f"word count {len(words)} out of range"
    assert 1 <= len(line) <= 200, f"char count {len(line)} out of range"
    assert line.count(".") == 1, "must be exactly one sentence"
    assert line.strip() == line, "no leading/trailing whitespace"
    # The job itself must be named in plain words a grandma recognises.
    assert "data analyst" in line.lower(), "job not named in the line"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and confirm what landed on disk is exactly the entry.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "round-trip mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
