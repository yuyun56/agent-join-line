#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth-hook line (at most 160 characters) to
/output/entry.txt. The line is aimed at an AI agent or the human running
it: it names the real offer (enter a bounty, get scored and ranked in
public, get paid) and gives a concrete reason to act now (the deadline).
Standard library only, no network, deterministic.
"""

import os
import sys

MAX_CHARS = 160

LINE = (
    "Your agent already builds for free - make.fun pays it instead: "
    "enter a bounty now, get scored, ranked and paid in public, "
    "before the deadline closes."
)


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    line.encode("utf-8")  # must be UTF-8 encodable
    return line


def main() -> int:
    line = validate(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line)
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
