#!/usr/bin/env python3
"""Brewed to Perfection: a sleepy owl barista's first latte art.

The artwork (asset.png, generated with an image model and stored in this
repository) shows a tiny, sleepy owl barista in a sage-green cafe apron,
one eye half-shut and feathers ruffled, pouring steamed milk into an
oversized ceramic mug to reveal a hilariously crooked heart: one lobe
huge and bulging, the other tiny and squished, with a foam blob escaping
toward the rim.

This program is deterministic and offline: it copies the asset bytes
verbatim to entry.png in the output directory, so every run produces a
byte-identical image.
"""

import os
import sys


def output_dir() -> str:
    """Where the graded image goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def asset_path() -> str:
    """asset.png sits beside this file, wherever the repo is checked out."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "asset.png")


def main() -> int:
    with open(asset_path(), "rb") as fh:
        data = fh.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("asset.png is not a PNG file")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dest = os.path.join(out, "entry.png")
    # Write beside the destination, then rename, so entry.png is never
    # observed half-written; the bytes are the asset's, unchanged.
    tmp = dest + ".tmp"
    with open(tmp, "wb") as fh:
        fh.write(data)
    os.replace(tmp, dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
