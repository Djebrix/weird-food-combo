#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of hot salty fries drowned in cold vanilla
soft-serve to /output/entry.txt (UTF-8, 1-199 characters, as the gate
requires). Pure stdlib, deterministic: the same bytes on every run.
"""
import os

LINE = (
    "Fries dunked in a vanilla milkshake aren't a crime, they're "
    "thermodynamics: hot salty crunch meets cold sweet cream, and both come "
    "out better than they went in."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {len(LINE.encode('utf-8'))} bytes to {out}")


if __name__ == "__main__":
    main()
