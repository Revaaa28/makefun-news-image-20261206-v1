#!/usr/bin/env python3
"""Entry point for the make.fun bounty news-image-20261206.

The poster is rendered ahead of time by draw.py and committed to
this repository as entry.png (the grading environment has no
Pillow available, so the drawing cannot happen at run time). This
program therefore only copies the committed image into the output
directory, using nothing beyond the Python standard library, and
produces byte-identical output on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.png"),
                    os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
