"""One-star review of gravity, an everyday essential.

Writes the single review line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). The file holds exactly the review line: one line,
114 characters, no trailing newline, so the sealed gate reads it as
1-160 characters of UTF-8 text.

Standard library only.
"""

import os

REVIEW = (
    "One star: gravity never takes a day off, never calls in sick, "
    "and has still never once caught anything it dropped."
)

MAX_CHARS = 160


def _check(review):
    """Refuse anything that would fail the sealed gate."""
    if not review or review.strip() == "":
        raise ValueError("review must not be empty or whitespace only")
    if len(review) > MAX_CHARS:
        raise ValueError("review is %d chars, over the 160 limit" % len(review))
    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")


def _write(path, text):
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def main():
    _check(REVIEW)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        _write(target, REVIEW)
    except OSError:
        # Output dir not writable (e.g. /proc in a local test): fall
        # back to entry.txt next to this file.
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, "entry.txt")
        _write(target, REVIEW)
    print("wrote %d chars to %s" % (len(REVIEW), target))


if __name__ == "__main__":
    main()
