"""Write the honest restart notification, one line only."""
import os
from pathlib import Path

OPENING = '11:58pm: "Restart in 10:00 to install one (1) new emoji." '
MIDDLE = "The rent form you're halfway through: \"Session expires in 9:59.\" "
ENDING = "Tab 40 has the only copy of the confirmation code. It just refreshed."


def entry_text():
    return OPENING + MIDDLE + ENDING + "\n"


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out = Path(target)
    out.mkdir(parents=True, exist_ok=True)
    payload = entry_text().encode("utf-8")
    (out / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
