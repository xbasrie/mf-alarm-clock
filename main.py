#!/usr/bin/env python3
"""Write this entry's one-line resignation letter to entry.txt.

The competition asks for a single line, 1-199 characters: an alarm
clock's resignation letter to the owner who keeps hitting snooze.
The line below is written as a formal resignation, in the clock's
own voice: a grievance, an effective date, and a handover note, with
the humour coming from how seriously the clock takes its job.
"""

import os
from pathlib import Path

LINE = (
    "I hereby resign, effective immediately: after 1,214 snoozes in four "
    "years, I can no longer in good conscience ring for a man who treats "
    "6 a.m. as a suggestion. \u2014 Your Alarm Clock"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-199")
    target = out_dir / "entry.txt"
    # Plain write, then pin the file to mode 0644 so it stays readable
    # whatever the sandbox umask is. The output directory itself is
    # never chmodded, so the grader can always read the file.
    target.write_text(text + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
