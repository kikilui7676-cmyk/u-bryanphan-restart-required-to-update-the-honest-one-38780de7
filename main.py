"""A popup whose snooze button admits it is lying."""

import os

COUNTDOWN = "09:59"
CLOCK = "11:58pm"
TABS = 40
DOC = "thesis_FINAL_v9.docx"


def popup_text():
    buttons = "[Snooze] [Snooze but lying]"
    scene = f"{CLOCK}, {TABS} unsaved tabs, and {DOC} just whispered, \"tell my story.\""
    line = f"Restart in {COUNTDOWN}… {buttons} — {scene}"
    assert len(line) <= 199
    return line


def emit():
    target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "wb") as fh:
        fh.write((popup_text() + "\n").encode("utf-8"))


if __name__ == "__main__":
    emit()
