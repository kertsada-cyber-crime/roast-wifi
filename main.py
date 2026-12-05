#!/usr/bin/env python3
"""Roast your Wi-Fi in one line.

Writes a single 91-character roast to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt). Deterministic, no network,
no dependencies.
"""

import os

LINE = (
    "My Wi-Fi works fine all day, then dies the second I join a meeting, "
    "like it saw the agenda."
)


def main() -> None:
    # The gate reads exactly one line of 1-180 chars: no trailing newline,
    # so the file holds nothing but the roast itself.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
