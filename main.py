#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line -- entry.

Writes one line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoes it to stdout.

The brief wants a guilty pillow defending itself. Courtroom
framing gives it nerve and logic of its own: the owner snoozed
three alarms (the real culprit), then blamed the one witness
who physically cannot press snooze. The twist -- no hands --
is the alibi and the punchline in the same breath.
"""
import os

LINE = "Your Honor, he snoozed three alarms, then blamed the only witness without hands."
MAX_CHARS = 160


def validate(line: str) -> int:
    assert "\n" not in line
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    assert "snoozed three alarms" in line  # owner's guilt, on record
    assert line.endswith("without hands.")  # the alibi twist
    return len(line)


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
