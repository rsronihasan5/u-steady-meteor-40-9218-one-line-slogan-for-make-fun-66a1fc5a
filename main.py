#!/usr/bin/env python3
"""One-line slogan entry for make.fun's "One-Line Slogan for make.fun" bounty.

Writes the chosen slogan to entry.txt in the output directory.
Standard library only. Deterministic: same bytes every run.
"""

import os
import tempfile

ENTRY = "Ship it, win it, bank it \u2014 make.fun."
EXPECTED_BYTES = ENTRY.encode("utf-8")


def validate(entry: str) -> None:
    """The sealed scorer only accepts 1-140 chars, one line, not only whitespace."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("entry must not contain control characters")
    if not 1 <= len(entry) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(entry))


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: a crash mid-write can never leave a partial entry.txt.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(EXPECTED_BYTES)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
        os.chmod(path, 0o644)  # mkstemp makes 0600; keep the usual readable mode.
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Read-back check: the bytes on disk must be exactly the entry bytes.
    with open(path, "rb") as f:
        if f.read() != EXPECTED_BYTES:
            raise RuntimeError("entry.txt bytes do not match the entry")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
