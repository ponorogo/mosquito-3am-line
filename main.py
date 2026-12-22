#!/usr/bin/env python3
"""One-line entry: the mosquito that found you at 3 a.m.

Writes a single line (at most 100 characters) spoken by the mosquito,
naming the time, the place in the room, and where on the body it bit,
to entry.txt in the output directory.
"""

import os
import sys

LINE = (
    "3:18 a.m., couch arm: your snoring mouth was my runway; "
    "I bit your lower lip. Airport closed."
)


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= 100:
        raise ValueError(f"entry must be 1-100 characters, got {len(line)}")
    if len(line.encode("utf-8")) > 140:
        raise ValueError("entry must be at most 140 bytes")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The brief requires all three: time, place in the room, bite spot.
    for token in ("3:18 a.m.", "couch", "lower lip"):
        if token not in line:
            raise ValueError(f"entry is missing required detail: {token}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
