"""Write the one-line office joke to /output/entry.txt.

The twist: open-plan transparency makes the deadline public
property, while whoever keeps moving it stays anonymous.
"""

import os
import sys
from pathlib import Path

SETUP = (
    "Our office is open-plan for transparency: my deadline is "
    "public property, "
)
PUNCHLINE = "but whoever keeps moving it is in witness protection."
ENTRY = SETUP + PUNCHLINE
MAX_CHARS = 200


def validate(entry: str) -> str | None:
    """Return a gate-failure message, or None when the entry passes."""
    if not 1 <= len(entry) <= MAX_CHARS or not entry.strip():
        return f"entry fails the gate: {len(entry)} chars"
    if "\n" in entry or "\r" in entry or entry != entry.strip():
        return "entry must be one unpadded line"
    if not SETUP.strip() or not PUNCHLINE.strip():
        return "setup and punchline must both be present"
    return None


def main() -> int:
    problem = validate(ENTRY)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes((ENTRY + "\n").encode("utf-8"))
    if target.read_bytes() != (ENTRY + "\n").encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
