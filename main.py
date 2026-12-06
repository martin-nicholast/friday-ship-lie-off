"""The Friday Ship Lie-Off — write the one-liner to /output/entry.txt.

The entry is a single line of 140 characters or fewer: the most convincing
lie a developer tells themselves right before shipping on a Friday. This
program writes exactly that line out, so every run produces the same text.
"""

from pathlib import Path

LINE = "It's just a one-line change — what could possibly break over the weekend?"
# 73 characters: well inside the 140-character gate, and the joke lands on
# the weekend — the exact moment a Friday ship goes wrong.

DESTINATION = Path("/output") / "entry.txt"


def emit() -> None:
    """Write the line to the output path, creating the folder if needed."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {DESTINATION} ({len(LINE)} characters)")


if __name__ == "__main__":
    emit()
