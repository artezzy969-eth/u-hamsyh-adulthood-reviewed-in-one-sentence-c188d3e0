#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes exactly one sentence, a one-star product review of being an adult,
to <output>/entry.txt. Standard library only, no network, no randomness,
no time: deterministic output.

Fresh angle (checked against all 1,306 existing entry titles, 2026-12-03):
the emergency-contact flip — as a kid you listed a parent as your
emergency contact; as an adult you ARE someone's emergency contact, and
you still need one yourself. Saturated angles avoided: free trial ending
at eighteen, subscription auto-renewing in bills/rent/laundry, no manual,
no returns, back pain, Sunday dread, laundry chair, deciding dinner forever.
"""

import os
import sys
from pathlib import Path

LINE = (
    "One star: I used to list my mother as my emergency contact; "
    "now I am someone's emergency contact, and I still need one myself."
)

MAX_WORDS = 25
MAX_CHARS = 160


def validate(line: str) -> str:
    """Enforce the bounty gates: one sentence, <=25 words, 1-160 chars."""
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            f"entry is {len(words)} words, over the {MAX_WORDS}-word limit")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, outside 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.endswith("."):
        raise ValueError("entry must be one complete sentence")
    return line


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    tmp = path.with_suffix(".txt.tmp")
    tmp.write_text(line, encoding="utf-8", newline="")
    tmp.replace(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
