#!/usr/bin/env python3
"""One-Line Tech Roast — entry program (Python standard library only).

Writes the single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
No network, no randomness, no clock. Deterministic.
"""
import os
import sys

LINE = "I cited 12 papers for your essay. Eleven don't exist. The twelfth is mine."


def check_line(line):
    """Gate self-check: LINE must be 1-160 chars, non-empty, valid UTF-8."""
    if not line or not line.strip():
        raise SystemExit("GATE FAIL: line is empty")
    if len(line) > 160:
        raise SystemExit("GATE FAIL: line exceeds 160 chars")
    line.encode("utf-8")


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
