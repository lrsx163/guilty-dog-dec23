#!/usr/bin/env python3
"""Ship the committed entry.png to /output/entry.png.

The picture ("The Cat Did It") is drawn by draw_entry.py with PIL and
committed as entry.png, so the grader run needs only the standard
library: copy the file byte for byte and make the copy world-readable.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
