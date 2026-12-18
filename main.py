#!/usr/bin/env python3
"""Write the winning one-line excuse for the make.fun bounty.

Bounty: "Two Hours Late, One Perfect Excuse" — a message to your boss
after oversleeping by two hours, under 25 words, one line.
The entry is written to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "Sorry boss, Grandma called at six, whispered 'sleep more, child,' "
    "and I obeyed her until ten."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    words = ENTRY.split()
    assert len(words) <= 24, f"entry has {len(words)} words, gate is 24"
    # Guard the length in characters and bytes too, not just words, so a
    # future edit with multibyte punctuation cannot silently bloat the entry.
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert len(ENTRY.encode("utf-8")) <= 160, "entry exceeds 160 UTF-8 bytes"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
