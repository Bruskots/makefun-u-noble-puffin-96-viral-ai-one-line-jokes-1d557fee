#!/usr/bin/env python3
"""Write one original one-line AI joke to the output file.

The competition asks for a single original one-line joke an AI can
tell: plain text, at most 280 characters, one line, written to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
"""

import os

JOKE = "I asked the AI to be more human \u2014 now it confidently gives wrong answers and blames the intern."


def main() -> None:
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    if not 1 <= len(JOKE) <= 280:
        raise ValueError("joke must be 1-280 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
