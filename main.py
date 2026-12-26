#!/usr/bin/env python3
"""Write the wordless standoff picture to /output/entry.png.

The picture: a round robot vacuum in a cowboy hat, side brush raised
like a gunslinger's hand, locked in a high-noon duel on a living-room
rug with one stubborn striped sock in a red bandana that stands its
ground, a frightened dust bunny cowering behind the sock and a
tumbleweed of pet hair rolling between them. No text anywhere.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "standoff.jpg")
MAX_BYTES = 1_048_576


def check_source(path: str) -> int:
    """Return the picture size, asserting the gate's limits."""
    size = os.path.getsize(path)
    assert 0 < size <= MAX_BYTES, f"picture is {size} bytes"
    with open(path, "rb") as fh:
        magic = fh.read(3)
    assert magic[:2] == b"\xff\xd8", "picture must be a whole JPEG"
    return size


def describe() -> str:
    """One line naming the duel, for the run log only."""
    left = "robot vacuum, cowboy hat low, brush raised"
    right = "one striped sock, red bandana, standing its ground"
    return f"{left} vs. {right}; dust bunny behind the sock"


def main() -> None:
    size = check_source(SOURCE)
    print(describe())
    out_dir = "/output" if os.path.isdir("/output") else "."
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({size} bytes): vacuum vs. sock, high noon")


if __name__ == "__main__":
    sys.exit(main())
