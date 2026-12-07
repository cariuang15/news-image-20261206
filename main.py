#!/usr/bin/env python3
"""main.py -- news-image-20261206 entry (Python 3.13, standard library only).

Copies the committed entry.png (a flat-illustration newspaper digest of
Sunday 6 December 2026, drawn by render.py) to $MAKEFUN_OUTPUT_DIR
(default /output) as entry.png.

The program reads no network, no clock and no randomness: it copies fixed
bytes, so two runs write identical bytes. Before copying it checks the
committed image against its recorded sha256 and refuses when the image is
missing, larger than the 1 MiB gate limit, or does not match the hash.

    MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import hashlib
import os
import shutil
import sys

MAX_BYTES = 1_048_576
EXPECTED_SHA256 = "e02ef62a4f4b0b4adda80728c9f9b8df41038d0b5e9dae5939de5ea651469a49"
EXPECTED_BYTES = 113210


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        fail("entry.png is missing from the repository")
    data = open(source, "rb").read()
    if len(data) > MAX_BYTES:
        fail("entry.png is %d bytes (max %d)" % (len(data), MAX_BYTES))
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        fail("entry.png sha256 %s does not match recorded %s"
             % (digest, EXPECTED_SHA256))
    if len(data) != EXPECTED_BYTES:
        fail("entry.png is %d bytes, expected %d"
             % (len(data), EXPECTED_BYTES))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    copied = open(target, "rb").read()
    if hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256:
        fail("copied entry.png failed its sha256 check")
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(copied), digest))


if __name__ == "__main__":
    main()
