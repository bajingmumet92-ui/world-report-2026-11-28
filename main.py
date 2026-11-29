#!/usr/bin/env python3
"""Entry program for make.fun bounty news-image-20261128.

The picture the judge sees is drawn on one page (page.html) and rendered to
entry.png in this repository. The program only has to put those exact bytes at
/output/entry.png, twice, with no network, and it copies them.
"""

from pathlib import Path
import shutil

HERE = Path(__file__).resolve().parent
PICTURE = HERE / "entry.png"
OUTPUT = Path("/output/entry.png")


def copy_picture(src: Path = PICTURE, dest: Path = OUTPUT) -> Path:
    """Copy the shipped picture to the grader's output path."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)
    return dest


def main() -> None:
    dest = copy_picture()
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
