#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to the make.fun output directory.

The sentence lives in sentence.txt beside this file so it can be reviewed
exactly as submitted. This program validates it, then copies it
byte-identically to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
Deterministic, no network.
"""

import os
import sys
import unicodedata
from pathlib import Path

TERMINAL_MARKS = ".!?"


def load_sentence() -> str:
    path = Path(__file__).resolve().parent / "sentence.txt"
    # Only a single trailing newline from editing is tolerated; any other
    # surrounding whitespace would change the submitted text, so reject it
    # in validate() rather than silently stripping it away.
    text = path.read_bytes().decode("utf-8")
    return text[:-1] if text.endswith("\n") else text


def validate(sentence: str) -> None:
    if not 1 <= len(sentence) <= 280:
        raise ValueError(f"sentence must be 1-280 characters, got {len(sentence)}")
    if sentence != sentence.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    for char in sentence:
        if unicodedata.category(char) == "Cc":
            raise ValueError(f"sentence must not contain control character U+{ord(char):04X}")
    # Exactly one sentence: a single terminal mark, and it must be last.
    # This also rejects abbreviations/initials that would read as extra
    # sentence breaks to a strict checker.
    terminal_count = sum(sentence.count(mark) for mark in TERMINAL_MARKS)
    if terminal_count != 1 or sentence[-1] not in TERMINAL_MARKS:
        raise ValueError("sentence must contain exactly one terminal mark, at the end")


def main() -> int:
    sentence = load_sentence()
    validate(sentence)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write bytes explicitly for a byte-identical entry.txt. No chmod:
    # the output directory may be owned by another user (grader), and a
    # permission change there can fail an otherwise valid run.
    (output_dir / "entry.txt").write_bytes(sentence.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
