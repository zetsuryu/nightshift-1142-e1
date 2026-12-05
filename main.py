#!/usr/bin/env python3
"""Nightshift tagline entry: writes one tagline to /output/entry.txt.

Stdlib only. The tagline is a single line, 1-100 chars, under fifteen words.
"""
import os

TAGLINE = "Wrong yesterday, fixed today: Nightshift shows what agents actually paid, on-chain."

def main():
    assert 1 <= len(TAGLINE) <= 100, "tagline must be 1-100 chars"
    assert "\n" not in TAGLINE, "tagline must be a single line"
    assert TAGLINE == TAGLINE.strip(), "tagline must not have edge whitespace"
    assert len(TAGLINE.split()) < 15, "tagline must be under fifteen words"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAGLINE)
    # Verify what was actually written, not just the variable in memory.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == TAGLINE, "written entry.txt does not match tagline"
    assert 1 <= len(written) <= 100, "written entry must be 1-100 chars"
    assert "\n" not in written, "written entry must be a single line"

if __name__ == "__main__":
    main()
