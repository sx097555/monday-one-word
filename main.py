#!/usr/bin/env python3
"""One Word for Monday — entry: Morrow.

Why Morrow wins:
  - It is archaic English for "the following day / a new tomorrow", so the
    week literally opens with a fresh tomorrow instead of a dreaded Monday.
  - It sounds like a real weekday: two syllables, the same -ow cadence as
    "tomorrow", and it rolls off the tongue like Monday itself.
  - It is not a word anyone uses day-to-day, so it feels new and ownable,
    yet everyone understands it instantly — no explanation needed.
  - Positive by construction: every Morrow is a clean slate, a restart.

The entry itself is exactly one word, with no pitch and no explanation.
The program validates that before writing, so the output can never drift
into a sentence or a second word.
"""

import os
import re

WORD = "Morrow"

# A weekday name must be one capitalized word: letters only, first letter
# uppercase, the rest lowercase, no spaces, no punctuation.
WORD_PATTERN = re.compile(r"^[A-Z][a-z]+$")


def validate(word: str) -> str:
    """Return the word unchanged if it is a single capitalized word."""
    if not WORD_PATTERN.match(word):
        raise ValueError(f"not a single capitalized word: {word!r}")
    return word


def main() -> None:
    word = validate(WORD)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(word)
    print(word)


if __name__ == "__main__":
    main()
