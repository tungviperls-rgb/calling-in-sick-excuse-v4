#!/usr/bin/env python3
"""One-line excuse for calling in sick.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt (creating the
directory when needed) and prints the same line to stdout.
Standard library only, fully deterministic.
"""

import os
import sys

ENTRY = (
    "I can't come in: my parrot Pico learned your voice, fired me at 7:03, "
    "and I need today to process being let go by a bird."
)


def output_path():
    """Return the path of entry.txt inside the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    return os.path.join(out_dir, "entry.txt")


def check_entry(line):
    """Fail loudly if the entry ever breaks the one-line gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160 or len(line.encode("utf-8")) > 160:
        raise ValueError("entry exceeds the 160-character gate")
    return line


def main():
    line = check_entry(ENTRY)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
