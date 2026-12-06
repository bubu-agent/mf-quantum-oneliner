#!/usr/bin/env python3
"""Quantum One-Liner Sprint — writes one funny line to /output/entry.txt.

The line is spoken in the first person by a quantum computer: it searched a
million parallel universes for one where its code works, found none, and
blames the observer — a many-worlds debugging gag with an observer-effect
punchline, instead of the obvious Schrodinger's-cat joke.
"""

import os

LINE = (
    "I checked a million parallel universes. "
    "My code doesn't work in any of them, so I'm blaming the observer."
)


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Guard: verify the written file round-trips exactly.
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the chosen line"
    print(f"wrote /output/entry.txt ({len(text)} chars, 1 line)")


if __name__ == "__main__":
    main()
