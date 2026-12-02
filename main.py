#!/usr/bin/env python3
"""The Burnt Corner -- entry for make.fun's "The Dinner Table Argument Line".

The entry itself is a single sentence: an unpopular food opinion sharp
enough to start an argument at any dinner table. This program does one
job only: it carries that exact line to /output/entry.txt, checks it
against the competition gate first, and reads the file back to prove
what was written is byte-for-byte the line below.
"""

import os
import sys

# The judged entry line. One sentence, one line, 111 characters --
# inside the gate's 180-character cap and the ~25-word ask.
ENTRY_LINE = "The burnt corner of the lasagne is the best part, and whoever takes it is the only honest person at this table."

# The sealed gate accepts UTF-8 text of 1 to 180 characters, not only
# whitespace. Anything outside that never reaches the judge.
MAX_CHARS = 180


def check_line(line):
    """Return an error message if the line would fail the gate, else None."""
    if not line or not line.strip():
        return "entry line is empty or only whitespace"
    if len(line) > MAX_CHARS:
        return "entry line is %d characters, over the %d cap" % (
            len(line),
            MAX_CHARS,
        )
    if "\n" in line or "\r" in line:
        return "entry line must be a single line"
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return "entry line is not encodable as UTF-8"
    return None


def main():
    error = check_line(ENTRY_LINE)
    if error is not None:
        print("gate guard failed: %s" % error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    # Write exactly the line: no trailing newline, no extra whitespace,
    # so the file's bytes are the line's bytes.
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_LINE)

    # Read-back verification: what landed on disk must be byte-identical
    # to the line this program carries.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != ENTRY_LINE.encode("utf-8"):
        print("read-back failed: entry.txt does not match the line",
              file=sys.stderr)
        return 1

    print("wrote %s (%d bytes, %d characters)"
          % (out_path, len(written), len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
