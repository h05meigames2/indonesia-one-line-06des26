#!/usr/bin/env python3
"""Indonesia in One Line (make.fun bounty).

Writes a single original line promoting Indonesia to the world to
$output_dir/entry.txt. Pure stdlib, no network, deterministic.
"""

import os
import sys

LINE = (
    "I watched sunrise spill gold over Mount Bromo, ate rendang still "
    "steaming from a roadside warung, and fell asleep to waves lapping a beach "
    "no postcard ever captured; Indonesia does that to you in a single day."
)


def validate_line(line: str) -> list[str]:
    """Return a list of problems with the line; empty means it is valid."""
    problems: list[str] = []
    if not (1 <= len(line) <= 280):
        problems.append(f"line is {len(line)} chars, must be 1-280")
    if "\n" in line or "\r" in line or "\t" in line:
        problems.append("line must be a single line (no newline/tab)")
    if not line.strip():
        problems.append("line must not be only whitespace")
    if line != line.strip():
        problems.append("line must not have leading/trailing whitespace")
    if "  " in line:
        problems.append("line must not contain double spaces")
    if not line.endswith((".", "!", "?")):
        problems.append("line must end with a sentence-ending punctuation mark")
    return problems


def main() -> int:
    # Gate checks, mirroring the competition gate: UTF-8 text, 1-280 chars,
    # one line, not only whitespace.
    problems = validate_line(LINE)
    if problems:
        for problem in problems:
            print(f"invalid line: {problem}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    # Re-read and verify byte-for-byte what the judge will read.
    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    if content != LINE + "\n":
        print("verification failed: file content differs", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)}-character line to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
