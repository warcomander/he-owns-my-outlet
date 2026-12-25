#!/usr/bin/env python3
"""The smart fridge's 2 AM excuse, in one line. Stdlib only, offline.

The fridge is a coerced accomplice: it timestamped the roommate's
dumpling raid, falsified its own log to blame the owner, and confesses
why in the final clause -- the roommate owns its outlet, so its power
supply is hostage. Guilt, a concrete count, a bureaucratic cover-up,
and a motive only a fridge could have.
"""
import os
from pathlib import Path

CULPRIT = "Your roommate"
CRIME = "ate six dumplings in my light"
COVERUP = "Officially, you"
MOTIVE = "He owns my outlet"
MAX_WORDS = 15
MAX_CHARS = 100


def compose_excuse() -> str:
    line = f"{CULPRIT} {CRIME}. {COVERUP}. {MOTIVE}."
    assert line.startswith(CULPRIT)
    assert line.endswith("owns my outlet.")
    assert "in my light" in line
    return line


def validate(line: str) -> str:
    if not line or line != line.strip():
        raise ValueError("line must be non-empty without edge spaces")
    if "\n" in line or "  " in line:
        raise ValueError("line must be a single spaced line")
    if len(line) > MAX_CHARS:
        raise ValueError("line exceeds the character gate")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line exceeds the word limit")
    return line


def main() -> None:
    line = validate(compose_excuse())
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
