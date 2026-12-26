#!/usr/bin/env python3
"""Wordless standoff entry: copy the bundled picture to the output path.

The artwork shows a round robot vacuum and one stubborn sock locked in a
western-style duel on a living-room rug. This program simply delivers that
picture, byte for byte, to /output/entry.png where the grader expects it.
"""

import os
import shutil


def deliver(source: str, destination: str) -> int:
    """Copy the picture out and return how many bytes were delivered."""
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled entry.png is not a PNG file")
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(source, destination)
    return os.path.getsize(destination)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    destination = os.path.join("/output", "entry.png")
    delivered = deliver(source, destination)
    print(f"wrote {destination} ({delivered} bytes)")


if __name__ == "__main__":
    main()
