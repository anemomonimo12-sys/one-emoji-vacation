#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — make.fun entry.

Writes exactly one emoji to /output/entry.txt: a sailboat, the dream of
sailing off to somewhere far away. Fully deterministic, no network,
no secrets, reads nothing outside this repository.
"""

import os

EMOJI = "\u26f5"  # SAILBOAT
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
