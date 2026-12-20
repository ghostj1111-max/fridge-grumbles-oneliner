"""Writes one 2 AM complaint from the refrigerator to /output/entry.txt."""

import sys
from pathlib import Path

MAX_CHARS = 139
GRUMBLE = "It's 2 AM, Greg. Use a fork. I kept that wedding cake longer than you kept your wife."


def check(line: str) -> str:
    """Refuse anything that is not a single non-blank line within the limit."""
    if not line.strip() or len(line.splitlines()) != 1:
        raise ValueError("the fridge gets exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} characters, the limit is {MAX_CHARS}")
    return line


def main() -> None:
    # The grader reads /output; pass another folder to try it locally.
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    line = check(GRUMBLE)
    (out_dir / "entry.txt").write_bytes(line.encode("utf-8"))
    print(line)


if __name__ == "__main__":
    main()
