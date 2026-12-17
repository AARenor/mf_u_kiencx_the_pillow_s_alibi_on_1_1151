#!/usr/bin/env python3
"""Write the pillow's alibi line for a make.fun bounty entry."""

import os
import sys
from pathlib import Path

TEXT = (
    "I let you sleep through the alarm. In my defense, you were having a dream "
    "about quitting and I wanted to see how it ended. It ended at 9:40."
)


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    return os.environ.get("OUTPUT_DIR", "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    dest = Path(output_dir())
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
