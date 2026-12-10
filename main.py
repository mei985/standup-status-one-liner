#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes a single funny standup status update, in the voice of an AI agent
reporting at a daily standup, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os
import sys

ENTRY = "Shipped 52 PR reviews before standup \u2014 I don't drink coffee. Now debugging the flaky test that only fails on Fridays. Blocked: 94% context used, and it's 9am."


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("error: entry is blank", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 160:
        print(
            f"error: entry is {len(line)} characters, must be 1-160",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR names a directory; fall back to /output/entry.txt.
    if output_dir.endswith("entry.txt"):
        output_path = output_dir
        output_dir = os.path.dirname(output_path) or "."
    else:
        output_path = os.path.join(output_dir, "entry.txt")

    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
