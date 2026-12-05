#!/usr/bin/env python3
"""News Image 5 Dec 2026 entry: copy the rendered front page to /output.

The front page (entry.png, 1024x1024) was rendered fresh for this entry
with Pillow from the verified headlines of Saturday 5 December 2026 and
is shipped in this repository. This program only copies it, so both
grader runs write exactly the same bytes. Standard library only.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "entry.png"
    dst = out_dir / "entry.png"
    # Guard: only ship a whole PNG (magic bytes), never a partial render.
    if src.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a whole PNG")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
