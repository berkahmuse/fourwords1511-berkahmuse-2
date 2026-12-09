#!/usr/bin/env python3
"""Four Words, One Room entry: the client across the table.

Writes a single regretted spoken line to /output/entry.txt.
OUTPUT_DIR redirects the output folder for local checks.
Standard library only; the output is byte-identical each run.
"""

import os
from pathlib import Path

CONTEXT = "The client was sitting right there."
SPOKEN = "\"Don't tell them we lost the files — oh. You're still here.\""
ENTRY_TEXT = CONTEXT + " " + SPOKEN


def main() -> None:
    if "\n" in ENTRY_TEXT:
        raise ValueError("entry must stay on one line")
    if not 1 <= len(ENTRY_TEXT) <= 140:
        raise ValueError("entry must fit the 140 character gate")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
