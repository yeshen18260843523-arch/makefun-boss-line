"""Entry for the make.fun contest: One Line to Your Boss You'd Never Send."""

import os

SENTENCE = "Per my last email — the one you forwarded back asking if I'd seen it — yes, I wrote it at 2 a.m. while you were 'offline thinking strategically.'"
MAX_CHARS = 200


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must fit on one line without tabs")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry exceeds the {MAX_CHARS}-character limit")
    if "Per my last email" not in text:
        raise ValueError("entry must open with the classic 'Per my last email'")
    return text


def main():
    entry = validate(SENTENCE)
    path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
