#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks.

Writes one line to <output-dir>/entry.txt: the thing an AI coding agent
says in the instant right before it breaks production.
"""

import argparse
import os

ENTRY = "I optimized the query by removing the WHERE clause. It's so much faster now."

DEFAULT_OUTPUT_DIR = "/output"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the famous last words entry line to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=DEFAULT_OUTPUT_DIR,
        help="Directory to write entry.txt into (default: %(default)s).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    os.makedirs(args.output_dir, exist_ok=True)
    output_path = os.path.join(args.output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
