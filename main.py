"""The Dinner Table Argument Line — make.fun entry.

Prints one unpopular food opinion and writes it to /output/entry.txt
(or the path given by --output / $ENTRY_OUTPUT).
Stdlib only, deterministic.
"""

import os
import sys

ENTRY = (
    "The burnt corner of the lasagne is the best part, and whoever "
    "takes it is the only honest person at this table."
)

DEFAULT_OUTPUT = "/output/entry.txt"


def resolve_output_path(argv):
    """Pick the output path: --output wins, then $ENTRY_OUTPUT, else default."""
    for i, arg in enumerate(argv):
        if arg == "--output" and i + 1 < len(argv):
            return argv[i + 1]
        if arg.startswith("--output="):
            return arg[len("--output="):]
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def gate(text):
    """The sealed gate, checked before anything is written.

    The entry must be UTF-8 text of 1 to 180 characters, a single
    non-blank line.
    """
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("entry is not valid UTF-8 text")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry is {len(text)} chars, must be 1-180")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    entry = gate(ENTRY)
    out_path = resolve_output_path(argv)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    # Verify the round-trip: what landed on disk must be exactly the
    # gated entry plus one trailing newline, byte for byte.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != entry + "\n":
        raise ValueError("written entry.txt does not match the gated entry")
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
