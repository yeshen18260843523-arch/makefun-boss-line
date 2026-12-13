"""One-line entry: the line to your boss you would never send."""

import os

SENTENCE = (
    "Thanks for presenting my 2 a.m. deck as 'something the team threw "
    "together' — the team was me, the throw was you, and my name was on "
    "slide one."
)
MAX_CHARS = 200
REQUIRED_MARKERS = ("slide one",)


def validate(text):
    """Return text unchanged if it passes every entry rule."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if any(ch in text for ch in ("\n", "\r", "\t")):
        raise ValueError("entry must fit on one line, with no tabs")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds {MAX_CHARS} characters: {len(text)}")
    missing = [marker for marker in REQUIRED_MARKERS if marker not in text]
    if missing:
        raise ValueError(f"entry is missing marker(s): {missing}")
    return text


def main():
    entry = validate(SENTENCE)
    destination = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(destination, "w", encoding="utf-8", newline="") as out:
        out.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
