#!/usr/bin/env python3
"""Copy the shipped front page into the harness output directory.

Reads MAKEFUN_OUTPUT_DIR from the environment, creates it if needed,
and copies entry.png next to this file to $MAKEFUN_OUTPUT_DIR/entry.png.
Deterministic: the output is a byte-for-byte copy of the shipped image.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        sys.stderr.write("MAKEFUN_OUTPUT_DIR is not set\n")
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
