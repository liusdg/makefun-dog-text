#!/usr/bin/env python3
"""Entry: The Funniest Text Your Dog Would Send You."""
import os

LINE = (
    "Woof. I ate the entire loaf. I would like to deny it, but I was at the "
    "scene and also covered in crumbs."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    """Return the finished line, trimmed of stray whitespace."""
    return LINE.strip()


def char_count():
    """Character length of the delivered line, for the 160-char cap."""
    return len(compose_line())


def main():
    assert 1 <= char_count() <= 160, "line must be 1..160 characters"
    assert "\n" not in compose_line(), "line must be a single line"
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as fh:
        fh.write(compose_line() + "\n")


if __name__ == "__main__":
    main()
