#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — one line, written to /output/entry.txt."""
import os
from pathlib import Path

LINE = (
    "Pocket Sunshine Day: send someone a photo of today's sky "
    "and keep theirs as your wallpaper until bedtime."
)


def main() -> None:
    """Write the tiny holiday line to /output/entry.txt and print it."""
    if len(LINE) > 140:
        raise ValueError(f"entry line is {len(LINE)} characters; limit is 140")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
