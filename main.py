#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the review a cat would write about its human's
life choices -- to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys
from pathlib import Path

# The review: one line, at most 199 characters, in the cat's own voice.
# Concrete behaviours, a time marker, and the verdict at the end.
ENTRY = (
    "3 a.m.: I knocked his glass off the table, parked myself on his laptop, "
    "and he still got up to feed me before his 6 a.m. shift. "
    "Zero backbone. Five stars."
)


def resolve_output_dir() -> Path:
    """Resolve the output directory the way the harness expects.

    - MAKEFUN_OUTPUT_DIR unset -> ./out (repo root)
    - absolute            -> use as-is
    - relative            -> resolve from the repo root
    """
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not raw:
        return Path(__file__).resolve().parent / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return Path(__file__).resolve().parent / path


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 199:
        print(f"error: entry is {len(text)} chars, over the 199 limit",
              file=sys.stderr)
        return 1

    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
