#!/usr/bin/env python3
"""Emit the one-line excuse for a 400-line Hello World config."""

import argparse
import os
import sys

ENTRY = "I didn't add 400 lines to print Hello World; I added a compliance department so nobody could prove it was only Hello World."

MAX_ENTRY_CHARS = 500


def validate_entry(entry):
    """Return an error message if entry is not a clean single line."""
    if not entry.strip():
        return "entry must be one non-empty line"
    if entry != entry.strip():
        return "entry must not have leading or trailing whitespace"
    if "\n" in entry or "\r" in entry:
        return "entry must be one non-empty line"
    if len(entry) > MAX_ENTRY_CHARS:
        return f"entry exceeds {MAX_ENTRY_CHARS} characters ({len(entry)} given)"
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the entry line to a text file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: %(default)s)",
    )
    args = parser.parse_args(argv)

    error = validate_entry(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    try:
        os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
        with open(args.output, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
        os.chmod(args.output, 0o644)
    except OSError as exc:
        print(
            f"error: could not write entry to {args.output}: {exc}",
            file=sys.stderr,
        )
        return 1

    print(
        f"wrote {len(ENTRY)} characters "
        f"({len(ENTRY.encode('utf-8'))} bytes) to {args.output}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
