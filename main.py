#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest (max 240 chars)."""
import os

ENTRY = (
    "Robots didn't storm in: the vacuum mapped my flat, the fridge "
    "started judging leftovers, and the doorbell now interviews guests "
    "like a bouncer; I just pay rent."
)


MAX_CHARS = 240


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
