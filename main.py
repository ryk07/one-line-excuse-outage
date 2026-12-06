#!/usr/bin/env python3
"""One-line excuse for breaking production.

Writes a single original excuse (<=180 chars) to /output/entry.txt.
Stdlib only; resolves paths from __file__, never from the cwd.
"""
import os

LINE = (
    "I ran the migration exactly as written. It turns out "
    "'DROP TABLE users CASCADE' was not, in fact, a comment "
    "\u2014 and the backup was in the same transaction."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-180 UTF-8 characters.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
