#!/usr/bin/env python3
"""Moving In With the Fern.

An empty coffee cup texts its ultimatum: refill by 3:15, or it moves
in with the fern — she, at least, gets watered on schedule.
"""
import os
import sys

LINE = "refill me by 3:15 or i'm moving in with the fern — she gets watered on schedule"


def output_paths():
    """Yield candidate entry.txt locations, judge path first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield os.path.join(env_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join("output", "entry.txt")
    yield "entry.txt"


def main():
    for path in output_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            break
        except OSError:
            continue
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
