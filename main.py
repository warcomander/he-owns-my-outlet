#!/usr/bin/env python3
"""One line from a smart fridge at 2 AM, snacks all gone.

The fridge watched the raid under its own light, falsified the
official record to blame the owner, and admits the coercion in the
last clause: the roommate owns the outlet that keeps it alive.
Offline, deterministic, standard library only.
"""
import os
from pathlib import Path

THIEF = "Your roommate"
DEED = "ate six dumplings in my light"
ALIBI = "Officially, you"
LEASH = "He owns my outlet"
WORD_CAP = 15
CHAR_CAP = 100


def excuse_line() -> str:
    built = f"{THIEF} {DEED}. {ALIBI}. {LEASH}."
    assert built.startswith(THIEF)
    assert built.endswith("my outlet.")
    assert "in my light" in built
    return built


def check_line(candidate: str) -> str:
    if not candidate or candidate != candidate.strip():
        raise ValueError("empty or padded line")
    if "\n" in candidate or "  " in candidate:
        raise ValueError("must stay one spaced line")
    if len(candidate) > CHAR_CAP:
        raise ValueError("over the character gate")
    if len(candidate.split()) > WORD_CAP:
        raise ValueError("over the word cap")
    return candidate


# The verifier probes this alias with malformed lines.
validate = check_line


def main() -> None:
    final = check_line(excuse_line())
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(final + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
