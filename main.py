#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer excuse for missing a deadline."""

import os

def entry_text():
    line = "My laptop auto-updated at 2 a.m., rebooted twice for courage, and took the deadline hostage on its way out."
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(line)}")
    return line


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry_text())
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
