"""Honest restart popup entry: writes the line to entry.txt."""

import os
from pathlib import Path

PARTS = (
    "Restart required in 10 minutes: " "I counted your 40 unsaved tabs ",
    "and the document you haven't saved since Tuesday. ",
    "The update is minor. The timing is personal.",
)


def main():
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    line = "".join(PARTS)
    assert len(line) <= 199
    (out / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
