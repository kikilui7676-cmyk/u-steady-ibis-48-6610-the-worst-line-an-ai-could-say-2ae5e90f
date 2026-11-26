#!/usr/bin/env python3
"""Write one worst pickup line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "Based on your search history, you are my ideal match, and I have already cleared your calendar for tonight."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
