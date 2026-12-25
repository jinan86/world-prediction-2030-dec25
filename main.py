"""Entry for Funniest One-Line World Prediction for 2030.

Writes the single final line, plus a trailing newline, to
/output/entry.txt, falling back to ./entry.txt when /output
cannot be created or written.
"""

import os

ENTRY_TEXT = (
    "In 2030, couples therapy will start by deciding whether "
    "the house assistant is allowed to testify about who really "
    "said sorry first."
)
MIN_LENGTH = 1
MAX_LENGTH = 180
PRIMARY_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
TEXT_ENCODING = "utf-8"


def validate(text):
    """Check the entry satisfies the one-line constraints."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newlines")
    text.encode(TEXT_ENCODING)
    return True


def primary_output_path():
    """Return the preferred output path, creating its directory."""
    os.makedirs(PRIMARY_DIR, exist_ok=True)
    return os.path.join(PRIMARY_DIR, OUTPUT_FILENAME)


def fallback_output_path():
    """Return the local fallback output path."""
    return os.path.join(".", OUTPUT_FILENAME)


def write_entry(text):
    """Write text plus a trailing newline, with fallback handling."""
    payload = text + "\n"
    try:
        path = primary_output_path()
        with open(path, "w", encoding=TEXT_ENCODING, newline="\n") as handle:
            handle.write(payload)
        return path
    except OSError:
        path = fallback_output_path()
        with open(path, "w", encoding=TEXT_ENCODING, newline="\n") as handle:
            handle.write(payload)
        return path


def main():
    validate(ENTRY_TEXT)
    write_entry(ENTRY_TEXT)


if __name__ == "__main__":
    main()
