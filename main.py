"""Entry for: The Funniest Excuse for Missing a Meeting.

One sentence, at most twenty words, that an employee could say to a boss
with a straight face. The joke: the rehearsal was so convincing that
memory filed it as the real delivery.
"""

import os
from pathlib import Path

# The excuse itself. Sixteen words, one breath, straight face.
EXCUSE = (
    "I rehearsed my update in the elevator so well I honestly "
    "believed I'd already delivered it."
)

CHAR_LIMIT = 150
WORD_LIMIT = 20


def check(text):
    """Raise if the line breaks the competition's form rules."""
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit is {CHAR_LIMIT}")
    words = text.split()
    if len(words) > WORD_LIMIT:
        raise ValueError(f"entry is {len(words)} words, limit is {WORD_LIMIT}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main():
    check(EXCUSE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} chars, {len(EXCUSE.split())} words")


if __name__ == "__main__":
    main()
