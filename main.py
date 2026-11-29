#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261128.

The picture the judge sees is one broadsheet page (page.html) rendered to
entry.png in this repository: the day's date, a lead on the Gulf blockade and
short reports from every region. The program only has to put those exact bytes
at /output/entry.png, twice, with no network, so it copies them.
"""

from pathlib import Path
import shutil
import sys

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")
# 1 MiB is the bounty's cap for the picture; a copy cannot change its size.
MAX_BYTES = 1024 * 1024


def copy_picture(src: Path = PICTURE, dest: Path = OUTPUT) -> Path:
    """Copy the shipped picture to the grader's output path."""
    if not src.is_file():
        raise SystemExit(f"missing picture: {src}")
    if src.stat().st_size > MAX_BYTES:
        raise SystemExit(f"picture over the 1 MiB cap: {src.stat().st_size} bytes")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    return dest


def main(argv: list[str]) -> int:
    dest = copy_picture()
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
