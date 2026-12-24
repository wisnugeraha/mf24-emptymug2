#!/usr/bin/env python3
"""Write one text message from an empty mug at 3 PM to entry.txt.

Output path precedence: argv[1] (a .txt file, or a directory to hold
entry.txt), then $OUTPUT_DIR/entry.txt, then /output/entry.txt.
The message is validated as a single line of 1-160 characters first.
"""
import os
import sys
from pathlib import Path

LINE = (
    "u up? it's 3pm, i'm bone dry, and you've read that email 4 times. "
    "refill me before i tell the stapler you talk to me more than your manager."
)


def output_path() -> Path:
    if len(sys.argv) > 1:
        arg = Path(sys.argv[1])
        return arg if arg.suffix == ".txt" else arg / "entry.txt"
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    assert LINE.strip(), "entry must not be only whitespace"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry must be 1-160 chars, got {len(LINE)}"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
