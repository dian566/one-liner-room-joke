#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — writes one programmer joke to /output/entry.txt.

One line, at most 140 characters, about a bug that got promoted to a feature.
"""

import os

ENTRY = "I told my manager the bug was a feature, and now it is on the roadmap with an owner, a deadline, and a launch party."

def main():
    # The gate wants 1-140 UTF-8 characters, not only whitespace, on a single line;
    # the punchline ("a launch party") only lands if the whole sentence stays intact.
    stripped = ENTRY.strip()
    if stripped != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read it back: the file on disk must be byte-identical to the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("written entry does not match")

if __name__ == "__main__":
    main()
