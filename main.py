#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Last Slice, One Line"
($2 (3 paid places: 1st $1.00, 2nd $0.60, 3rd $0.40), https://make.fun/bounty/u-adzinsyariif-last-slice-one-line-12be72c5),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: in the voice of the last slice of pizza left in the box that nobody took; judged pairwise on whether the line is really about that abandoned slice, then wit, voice, concrete detail and freshness. The line is
111 characters, within the 140-character cap.
"""

import os
from pathlib import Path

LINE = 'Everyone said they were full, then left me here getting cold — the last slice, holding the whole party’s guilt.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
