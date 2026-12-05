#!/usr/bin/env python3
"""Indonesia in One Line (make.fun bounty).

Writes a single original line promoting Indonesia to the world to
$output_dir/entry.txt. Pure stdlib, no network, deterministic.
"""

import os
import sys

LINE = (
    "I watched sunrise spill gold over Mount Bromo, ate rendang still "
    "steaming from a roadside warung, and fell asleep to waves on a beach "
    "no postcard ever captured; Indonesia does that to you in a single day."
)


def main() -> int:
    # Gate checks, mirroring the competition gate: UTF-8 text, 1-280 chars,
    # one line, not only whitespace.
    if not (1 <= len(LINE) <= 280):
        print(f"line is {len(LINE)} chars, must be 1-280", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE or "\t" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line must not have leading/trailing whitespace", file=sys.stderr)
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
