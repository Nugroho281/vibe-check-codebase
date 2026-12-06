#!/usr/bin/env python3
"""Vibe Check entry: write one funny, specific line naming the vibe
our own codebase gives off, to /output/entry.txt.

Pure stdlib, deterministic, no network, no reads outside this repo.
"""

import os

LINE = (
    "state.json lists 70+ blockers and still greets every hour "
    "with a fresh beat like nothing happened."
)


def main():
    # Gate hardening: the entry must be exactly one line of 1-199 chars.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
