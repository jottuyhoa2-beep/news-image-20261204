"""Copy the finished 4 December news picture to the grading folder.

The picture itself is stored in this repository as entry.png. This
entry point does nothing but place a copy of that file where the
grader expects it, so running it twice gives the same result both
times. Only the Python standard library is used here.
"""

import os
import shutil
from pathlib import Path


def run():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_root = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_root.mkdir(parents=True, exist_ok=True)
    dest = out_root / "entry.png"
    shutil.copyfile(source, dest)
    size = dest.stat().st_size
    print("copied entry.png to {} ({} bytes)".format(dest, size))


if __name__ == "__main__":
    run()
