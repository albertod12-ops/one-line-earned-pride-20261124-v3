#!/usr/bin/env python3
"""One line of earned pride: write the entry to /output/entry.txt.

The entry is a single fixed line. The program does nothing but put those
exact bytes in place, with mode 0644, every run the same.
"""

from pathlib import Path

# The line is the whole entry: one quiet moment, no setup, no moral.

LINE = "He tied his daughter's shoes with one hand for the first time since the accident, and she didn't even notice — she just ran."

OUT = Path("/output/entry.txt")


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_bytes(LINE.encode("utf-8"))
    OUT.chmod(0o644)


if __name__ == "__main__":
    main()
