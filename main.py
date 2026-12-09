#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown — make.fun entry (program/v1, Python 3.13, stdlib only).

Writes exactly one line — the out-of-office auto-reply — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader's container).
No trailing newline: the file is the line itself, nothing more.
Deterministic, no network, no randomness: every run writes the same bytes.
"""

import os
from pathlib import Path

LINE = "I'm out of the office until Monday, and my inbox is currently being guarded by my cat, who has already deleted three emails and sat on the rest."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
