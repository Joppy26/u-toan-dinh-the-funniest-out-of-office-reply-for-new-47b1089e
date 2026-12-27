#!/usr/bin/env python3
"""Write a single-sentence New Year's Day out-of-office reply."""

import os
from pathlib import Path

ENTRY = (
    "I'm out for New Year's Day, so this auto-reply is the hardest "
    "either of us will work today; I'll return January 2nd and "
    "bravely mark your email as read."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
