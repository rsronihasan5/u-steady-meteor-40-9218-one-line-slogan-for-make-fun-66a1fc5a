#!/usr/bin/env python3
"""One-line slogan entry for make.fun's "One-Line Slogan for make.fun" bounty.

Writes the chosen slogan to entry.txt in the output directory.
Standard library only. Deterministic: same bytes every run.
"""

import os

ENTRY = "Ship it, win it, bank it \u2014 make.fun."


def validate(entry: str) -> None:
    """The sealed scorer only accepts 1-140 chars, one line, not only whitespace."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(entry))


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
