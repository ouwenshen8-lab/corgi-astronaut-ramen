#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity (refined edition).

Writes the entry picture (a 1024x1024 JPEG shipped beside this file as
corgi.jpg) to /output/entry.png, exactly as the competition requires.
The sealed gate accepts a whole PNG or JPEG at that path, at most
1 MiB and 1024x1024 pixels; this program validates all three facts
before copying, and verifies the written bytes afterwards.

The refined picture: a cheerful corgi in a white-and-orange astronaut
suit with a clear bubble helmet floats inside a cozy station cabin,
slurping a weightless spiral of ramen with chopsticks. A floating
ramen cup, egg, narutomaki, scallion rings and broth droplets drift
around it, while Earth, a satellite and the Milky Way fill the huge
round window behind. Warm cabin light, a paw-print mission patch, a
tiny corgi plush in its own helmet, and a paw mug complete the scene.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "corgi.jpg")
DEST = "/output/entry.png"
MAX_BYTES = 1_048_576
EXPECTED = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) parsed from a JPEG's SOF marker."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("corgi.jpg is not a JPEG (missing SOI marker)")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("corgi.jpg is truncated (missing EOI marker)")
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
        if length < 2:
            raise ValueError("corrupt JPEG segment length")
        i += 2 + length
    raise ValueError("no JPEG frame header found")


def find_source():
    """The picture ships beside main.py; fall back to the working dir."""
    for candidate in (SOURCE, os.path.join(os.getcwd(), "corgi.jpg")):
        if os.path.isfile(candidate):
            return candidate
    raise FileNotFoundError("corgi.jpg not found beside main.py or in cwd")


def validate(data):
    """Check the gate's three rules and return (width, height)."""
    width, height = jpeg_size(data)
    if (width, height) != EXPECTED:
        raise ValueError(f"expected 1024x1024, got {width}x{height}")
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB cap")
    if len(data) < 10_000:
        raise ValueError("image is suspiciously small; refusing to ship")
    return width, height


def main():
    source = find_source()
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = validate(data)
    digest = hashlib.sha256(data).hexdigest()
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(source, DEST)
    with open(DEST, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != digest:
        raise OSError("written entry.png does not match the source image")
    print(f"wrote {DEST}: {width}x{height}, {len(data)} bytes "
          f"({len(data) / MAX_BYTES:.1%} of the 1 MiB cap), "
          f"sha256 {digest[:16]}...")
    return 0


if __name__ == "__main__":
    sys.exit(main())
