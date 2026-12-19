"""Emit the one-line excuse for the two-hours-late bounty.

The joke treats the snooze button as a negotiation table: five alarms
argue their case, sleep wins the debate, and the pillow becomes the
trophy carried into the office two hours late.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry boss, I set five alarms, negotiated with all five, "
    "won, and woke at 10 holding the trophy: my pillow."
)


def check_gates(text):
    """Refuse to ship anything outside the contest limits."""
    encoded = text.encode("ascii")  # raises if a non-ASCII char sneaks in
    assert "\n" not in text, "entry must stay on a single line"
    assert len(text.split()) <= 24, "word budget exceeded"
    assert len(text) <= 180, "character budget exceeded"
    assert len(encoded) <= 180, "byte budget exceeded"


def main():
    check_gates(EXCUSE)
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    folder = Path(configured or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="ascii")
    os.chmod(target, 0o644)
    # Read the file back so a truncated or altered write cannot pass silently.
    assert target.read_text(encoding="ascii") == EXCUSE + "\n"
    print(f"wrote {target} ({len(EXCUSE.split())} words, {len(EXCUSE)} chars)")


if __name__ == "__main__":
    main()
