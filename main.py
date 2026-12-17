#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — make.fun entry.

Writes one short apology message (under 25 words) to entry.txt in
$MAKEFUN_OUTPUT_DIR (falling back to /output) and prints it to stdout.
"""

import os
import stat
from pathlib import Path

MESSAGE = (
    "Sorry boss, I dreamed you ran the 8 a.m. standup, "
    "I said 'all good,' and woke at 10 still believing it."
)


def main() -> None:
    # Competition gate: the message must be under 25 words, on one line.
    assert "\n" not in MESSAGE, "message must be a single line"
    assert len(MESSAGE.split()) <= 24, "message must be at most 24 words"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(MESSAGE)


if __name__ == "__main__":
    main()
