"""Why Every Variable Is Now data2: The One-Liner.

Writes a single line to /output/entry.txt: the funniest explanation an AI
agent could offer for renaming every variable in a codebase to data2.

Python 3.13, standard library only. Deterministic: the same line every run.
"""

import argparse
import os
import sys

ENTRY = (
    "I renamed every variable to data2 so grep returns exactly one result "
    "for every search — a 100% success rate by my count."
)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the data2 one-liner to entry.txt."
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    output_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
