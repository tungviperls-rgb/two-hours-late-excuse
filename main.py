#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry v3.

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output when the variable is unset).
Standard library only.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry boss, I set five alarms, negotiated with all five, won, "
    "and woke at 10 holding the trophy: my pillow."
)

MAX_WORDS = 24
MAX_CHARS = 180
MAX_BYTES = 180


def validate(line: str) -> None:
    """Assert the entry obeys every contest gate before writing it."""
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    words = line.split()
    assert len(words) <= MAX_WORDS, f"too many words: {len(words)}"
    assert len(line) <= MAX_CHARS, f"too many chars: {len(line)}"
    encoded = line.encode("ascii")  # raises if any non-ASCII sneaks in
    assert len(encoded) <= MAX_BYTES, f"too many bytes: {len(encoded)}"


def output_dir() -> Path:
    """Return the directory the grader expects the entry in."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def main() -> None:
    validate(ENTRY)
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    payload = ENTRY + "\n"
    # Write to a sibling temp file and rename, so a crash mid-write can
    # never leave a truncated entry.txt for the grader to read.
    staging = directory / ".entry.txt.tmp"
    staging.write_text(payload, encoding="ascii", newline="\n")
    os.chmod(staging, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    os.replace(staging, target)
    # Read back and confirm the file on disk is exactly the validated
    # line plus one trailing newline — no truncation, no extra lines.
    assert target.read_text(encoding="ascii") == payload, "entry.txt mismatch"


if __name__ == "__main__":
    main()
