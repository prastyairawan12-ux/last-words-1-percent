#!/usr/bin/env python3
"""Write the "Last Words at 1 Percent" bounty entry to /output/entry.txt.

The entry line is written verbatim (UTF-8, no trailing newline) and then
read back and compared to catch any write failure.
"""

from pathlib import Path

# The exact submission line. Do not edit: the bounty gate is 1-200 chars
# and the entry is judged on this text as-is.
LINE = "1% left. Final words: the Wi-Fi password is on the fridge. Good luck, everyone."

OUTPUT_PATH = Path("/output/entry.txt")

# Bounty length gate (inclusive).
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_line(line: str) -> None:
    """Raise ValueError if the entry line is outside the 1-200 char gate."""
    length = len(line)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(
            f"entry line is {length} chars, outside the "
            f"{MIN_LENGTH}-{MAX_LENGTH} character gate"
        )


def write_entry(line: str, path: Path = OUTPUT_PATH) -> None:
    """Write the line to path with explicit UTF-8, then verify it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")

    # Verify-after-write: read back and compare exactly.
    written = path.read_text(encoding="utf-8")
    if written != line:
        raise RuntimeError(
            f"verify-after-write failed: {path} does not match the entry line "
            f"(read back {len(written)} chars, expected {len(line)})"
        )


def main() -> None:
    """Validate the entry line, write it to /output/entry.txt, verify it."""
    validate_line(LINE)
    write_entry(LINE)
    print(f"Wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
