#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the entry picture (a 1024x1024 JPEG shipped beside this file as
corgi.jpg) to /output/entry.png, as the competition requires. The gate
accepts a whole PNG or JPEG at that path, at most 1 MiB and 1024x1024.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "corgi.jpg")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576


def jpeg_size(data):
    """Return (width, height) parsed from a JPEG's SOF marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("corgi.jpg is not a JPEG")
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2 carry the frame size
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    raise ValueError("no JPEG frame header found")


def find_source():
    """The picture ships beside main.py; fall back to the working dir."""
    for candidate in (SOURCE, os.path.join(os.getcwd(), "corgi.jpg")):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("corgi.jpg not found beside main.py or in cwd")


def main():
    source = find_source()
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = jpeg_size(data)
    if (width, height) != (1024, 1024):
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB cap")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(source, DEST)
    if os.path.getsize(DEST) != len(data):
        raise OSError("written entry.png does not match the source image")
    print(f"wrote {DEST}: {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
