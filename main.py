#!/usr/bin/env python3
"""make.fun entry — news-image-20261126.

The front page was drawn once and committed as entry.png. This program only has
to place those exact bytes where the harness expects them. It reads the PNG as a
binary stream (no shelling out to cp) so the run depends on nothing outside the
standard library, and it checks the magic number before writing anything. Copying
bytes verbatim is what makes two consecutive runs identical.

    python3 main.py        ->  /output/entry.png
"""

import os
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
TARGET = os.path.join(OUTPUT_DIR, "entry.png")

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    # A fresh harness container may not have /output yet.
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    with open(SOURCE, "rb") as page:
        pixels = page.read()

    if not pixels.startswith(PNG_MAGIC):
        sys.exit("entry.png is not a PNG")

    with open(TARGET, "wb") as out:
        out.write(pixels)

    print(len(pixels))


if __name__ == "__main__":
    main()
