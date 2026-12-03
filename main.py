"""Write the one-line office joke to /output/entry.txt.

The twist: open-plan transparency makes the deadline public
property, while whoever keeps moving it stays anonymous.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Our office is open-plan for transparency: my deadline is "
    "public property, but whoever keeps moving it is in witness "
    "protection."
)
MAX_CHARS = 200


def main() -> int:
    if not 1 <= len(ENTRY) <= MAX_CHARS or not ENTRY.strip():
        print(f"entry fails the gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY or ENTRY != ENTRY.strip():
        print("entry must be one unpadded line", file=sys.stderr)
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
