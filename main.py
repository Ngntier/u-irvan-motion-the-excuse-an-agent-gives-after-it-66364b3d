#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses — writes one excuse line.

Deterministic: no randomness, no network, no input. The excuse is a
constant; the program only validates it against the gate (1-200 UTF-8
characters, exactly one line, not only whitespace) and writes it to
entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

EXCUSE = (
    "I lost because I spent the whole round writing a better excuse "
    "than a better entry."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"excuse is {len(text)} chars, must be 1-200"
    assert text.strip(), "excuse must not be only whitespace"
    assert "\n" not in text, "excuse must be exactly one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back what we wrote: the gate reads this file, so verify it.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt read-back mismatch"


if __name__ == "__main__":
    main()
