#!/usr/bin/env python3
"""Last Slice, One Line — a make.fun entry.

Writes a single funny line, in the first-person voice of the last pizza
slice left in the box, to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "Picked last again \u2014 even the burnt slice got taken. "
    "I'm congealing in the corner, rehearsing a goodbye nobody stayed to hear."
)


def main() -> None:
    # The sealed gate accepts exactly one line of 1-140 characters; guard the
    # invariant here so a future edit can never silently break the entry.
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert "\n" not in LINE, "entry must be a single line"

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
