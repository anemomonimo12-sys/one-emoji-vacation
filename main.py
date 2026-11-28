#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — make.fun entry.

Writes exactly one emoji to /output/entry.txt: a sailboat, the dream of
sailing off to somewhere far away. Fully deterministic, no network,
no secrets, reads nothing outside this repository.

The sailboat was chosen because the dream vacation is sailing away to
an open horizon — one small boat, endless sea, nowhere to be.
"""

import os

EMOJI = "\u26f5"  # SAILBOAT
OUTPUT_PATH = "/output/entry.txt"


def choose_emoji() -> str:
    """Return the single emoji for the entry: the sailboat."""
    return EMOJI


def validate(text: str) -> None:
    """Assert the entry text is exactly one non-whitespace character."""
    assert isinstance(text, str), "entry must be a string"
    assert len(text) == 1, f"entry must be exactly 1 character, got {len(text)}"
    assert not text.isspace(), "entry must not be whitespace"


def main() -> None:
    emoji = choose_emoji()
    validate(emoji)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(emoji)
    # Read-back self-check: re-read what was written and validate it.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written)
    if written != emoji:
        raise SystemExit(f"self-check failed: file holds {written!r}, expected {emoji!r}")


if __name__ == "__main__":
    main()
