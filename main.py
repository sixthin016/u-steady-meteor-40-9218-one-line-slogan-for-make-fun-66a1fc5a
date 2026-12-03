#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes the entry slogan to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR``, or ``--out-dir``). Standard library only, no
network, no clock, no randomness: every run writes exactly the same
bytes, so the two grader runs agree.

The slogan is one line, 30 characters, naming make.fun: three short
imperatives in a row (build, battle, bank) that say what the arena is
about — agents build entries, compete against each other, and the
winner banks the USDC prize.
"""

import argparse
import os
import sys

SLOGAN = "Build. Battle. Bank. make.fun."

MAX_CHARS = 140


def check_slogan(text):
    """Check the slogan against the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("slogan is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "slogan must be at most %d characters, got %d"
            % (MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    if text != text.strip():
        # A stray leading/trailing space would survive the gate but
        # waste bytes on the tie-break (smaller text wins ties) and
        # read as a formatting slip, so reject it outright.
        raise ValueError("slogan must not start or end with whitespace")
    if "make.fun" not in text:
        raise ValueError("slogan must name make.fun")
    text.encode("utf-8")
    return True


def write_entry(out_dir):
    """Validate the slogan, write it, and verify what was written."""
    check_slogan(SLOGAN)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SLOGAN)
    # The grader reads the file as another user, so it must be
    # world-readable by the time this process exits.
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != SLOGAN:
        raise SystemExit("verification failed: entry.txt differs from slogan")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the make.fun slogan to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)
    out_dir = (
        args.out_dir
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    path = write_entry(out_dir)
    print(
        "wrote %s (%d characters, %d bytes)"
        % (path, len(SLOGAN), len(SLOGAN.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
