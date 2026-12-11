"""Restart Required to Update: The Honest One-Line Popup.

Writes the single entry line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required to finish updating: the update is ready, your "
    "unsaved work is not, and 'Remind me later' is just 'lose it later' "
    "with better manners."
)


def main() -> None:
    line = " ".join(LINE.split())
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
