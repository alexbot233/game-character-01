#!/usr/bin/env python3
"""Write the one-line Yelp review to /output/entry.txt."""

from __future__ import annotations

import os
from pathlib import Path

# One line, deadpan, specific, absurd final detail.
REVIEW = (
    "One star: you spent two hours sculpting my jawline, skipped every tutorial, "
    "and now I'm parrying dragon fire with a decorative lute you looted from a bard's funeral."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
