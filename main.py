#!/usr/bin/env python3
"""One-line entry: the mosquito that found you at 3 a.m.

Writes a single line (at most 100 characters) spoken by the mosquito,
naming the time, the place in the room, and where on the body it bit,
to entry.txt in the output directory.
"""

import os
import sys

ENTRY = (
    "3:41 a.m. by your wife's pillow, I bit your left shoulder blade"
    "—she heard me first, played dead."
)
LINE = ENTRY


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
    for token in ("3:41 a.m.", "wife's pillow", "left shoulder blade"):
        if token not in line:
            raise ValueError(f"entry is missing required detail: {token}")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
