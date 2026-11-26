#!/usr/bin/env python3
"""Rejected Olympic Sports — make.fun entry.

Writes one funny single-line sport the Olympics rejected to
/output/entry.txt. The line is a made-up event that sounds like a
real broadcast: synchronised queue-jumping at the post office.
"""

import os
import sys

ENTRY = (
    "Synchronised queue-jumping: four athletes race to the front "
    "of a post office queue, judged on elbows, sighs and "
    "plausible deniability."
)

MAX_CHARS = 200


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # Verify the round-trip: what the judge reads must be exactly the line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("round-trip mismatch in /output/entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(line)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
