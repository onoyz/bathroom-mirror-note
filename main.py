"""A note left on the bathroom mirror for Raka to find.

Not a pep talk: the last of the hot water, the good towel, and
permission to skip the 6:10 a.m. shower concert, just for today.
Warmth you can actually use before coffee.
"""

from pathlib import Path

NOTE = (
    "Morning, Raka — I left you the last hot water and the good "
    "towel; the 6:10 a.m. shower concert is yours to skip today. ♥"
)
LIMIT = 140
SPOT = Path("/output/entry.txt")


def check_note(text):
    """Hold the note to the bounty's single-line limit."""
    if not text:
        raise ValueError("note is empty")
    if len(text) > LIMIT:
        raise ValueError(f"note runs {len(text)} chars, limit {LIMIT}")
    if text.strip() != text:
        raise ValueError("note carries edge padding")
    if any(mark in text for mark in "\n\r\t"):
        raise ValueError("note must fit on one line")


def stick_it():
    check_note(NOTE)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(NOTE, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != NOTE:
        raise OSError("mirror note on disk differs from the source")
    spare = LIMIT - len(NOTE)
    print(f"mirror note stored: {len(NOTE)} chars, {len(NOTE.split())} words, {spare} spare")


if __name__ == "__main__":
    stick_it()
