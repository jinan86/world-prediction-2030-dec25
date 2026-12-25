"""Funniest One-Line World Prediction for 2030 entry.

Writes one plain-text line (plus a trailing newline) to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local testing).
"""

import os

ENTRY = (
    "In 2030, couples therapy will start by deciding whether the house "
    "assistant is allowed to testify about who really said sorry first."
)

MAX_CHARS = 180


def validate(text):
    """Check the entry satisfies the competition rules; raise if not."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline characters)")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def main():
    line = validate(ENTRY)
    payload = (line + "\n").encode("utf-8")

    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(payload)
    except OSError:
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "wb") as f:
            f.write(payload)

    print(line)
    print("(%d characters, written to %s)" % (len(line), out_path))


if __name__ == "__main__":
    main()
