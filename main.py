#!/usr/bin/env python3
"""Write the one-line elevator excuse to /output/entry.txt (or argv[1])."""
import sys
from pathlib import Path

LINE = "I stopped between 6 and 7 because Mrs. Alvarez's perfume counts as a ninth passenger, and I am rated for eight."


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
