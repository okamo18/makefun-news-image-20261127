#!/usr/bin/env python3
"""Place the finished news image where the grader reads it.

Entry for make.fun's news-image-20261127 bounty. The picture itself is
drawn by draw_news.py from the verified news of Friday 27 November 2026;
this program copies entry.png into MAKEFUN_OUTPUT_DIR and checks the copy
is a 1024x1024 PNG under the 1 MiB limit before handing it over.
"""
import os
import shutil
import sys

EXPECTED = (1024, 1024)
LIMIT = 1048576
MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    raise SystemExit(message)


def check_png(path):
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != MAGIC:
        fail("entry.png is not a PNG file")
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if (width, height) != EXPECTED:
        fail(f"entry.png is {width}x{height}, expected 1024x1024")
    size = os.path.getsize(path)
    if size > LIMIT:
        fail(f"entry.png is {size} bytes, over the 1 MiB limit")
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    dst = os.path.join(out, "entry.png")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        fail("copy of entry.png is incomplete")
    size = check_png(dst)
    print(f"verified PNG {EXPECTED[0]}x{EXPECTED[1]}, {size} bytes")


if __name__ == "__main__":
    main()
