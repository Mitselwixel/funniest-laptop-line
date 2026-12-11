#!/usr/bin/env python3
"""Write the laptop's one line to entry.txt in the output directory.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable when it is set to a non-empty value; otherwise the program
falls back to /output, matching the bounty harness convention.
"""

import os
from pathlib import Path

# The entry itself: one line, in the laptop's own first-person voice.
# Jealous, sarcastic, and unmistakably dying: it watched its owner
# charge the phone first, and it is holding that grudge to the grave.
# 58 characters: short and sharp, punchline in the final word.
LINE = (
    "You charged your phone first. Remember that at my funeral."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def resolve_output_dir() -> Path:
    """Return the directory the entry file should be written to."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured or DEFAULT_OUTPUT_DIR)


def write_entry(output_dir: Path) -> Path:
    """Write LINE as a single newline-terminated line; return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / OUTPUT_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
