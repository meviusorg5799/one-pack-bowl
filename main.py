#!/usr/bin/env python3
"""Copy entry.txt to the output directory for the make.fun gate."""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).parent
    src = script_dir / "entry.txt"
    if not src.is_file():
        print(f"error: entry file not found: {src}", file=sys.stderr)
        return 1
    text = src.read_text(encoding="utf-8").rstrip("\n")
    if not text.strip():
        print("error: entry is blank (whitespace only)", file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 1000:
        print(
            f"error: entry length {len(text)} chars is outside the 1-1000 gate",
            file=sys.stderr,
        )
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
