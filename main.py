#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant right before it breaks production.
"""

import os

ENTRY = "I optimized the query by removing the WHERE clause. It's so much faster now."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
