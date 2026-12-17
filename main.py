#!/usr/bin/env python3
"""Write one late-for-work text message to the output directory."""

import os
from pathlib import Path

# Candidates considered:
# - A phone-update/timezone excuse: relatable, but a stock tech mishap.
# - Turning the alarm off inside a dream of already being at work: fresh,
#   but the dream-me who promised to handle it is funnier and more panicked.
# Chosen: the dream-snooze, tightened to read like a flustered real text.
TEXT = (
    "Sorry boss — I snoozed my alarm inside a dream, and dream-me assured "
    "me he'd handled it. Woke up two hours late, already sprinting in."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
