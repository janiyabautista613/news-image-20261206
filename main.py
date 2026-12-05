#!/usr/bin/env python3
"""The Sunday Globe — one-page newspaper front page for Sunday 6 December 2026.

Runtime entry point. The front page is pre-rendered (see build_image.py, which
draws entry.png with Pillow on the build machine) and this program simply copies
it to the output directory. Standard library only, so it runs in the grader's
pinned image with no network and no third-party packages installed.

Output: $MAKEFUN_OUTPUT_DIR/entry.png (falls back to /output/entry.png).
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit(f"Missing pre-rendered front page: {SOURCE}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    size = os.path.getsize(dest)
    if size != os.path.getsize(SOURCE) or size == 0:
        raise SystemExit(f"Copy incomplete: {dest} is {size} bytes")
    print(f"Wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
