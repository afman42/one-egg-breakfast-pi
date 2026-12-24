#!/usr/bin/env python3
"""Deterministic entry generator for make.fun: One Egg, One Seriously Upgraded Breakfast.

Writes a single plain-text line (<180 chars) to entry.txt in MAKEFUN_OUTPUT_DIR
(defaulting to /output). Uses only the Python standard library and no network.
"""

from pathlib import Path
import os

ENTRY_LINE = (
    "Fry one egg in two spoonfuls of heavy cream instead of oil: "
    "it bubbles down into caramelized brown-butter lace around crisp edges "
    "while the yolk steams velvety."
)


def validate_entry(line: str) -> None:
    assert 1 <= len(line) < 180, f"Invalid line length: {len(line)}"
    assert "\n" not in line and "\r" not in line, "Entry must be a single line"
    assert line == line.strip(), "Entry must not have leading or trailing whitespace"
    assert "http://" not in line and "https://" not in line and "#" not in line, (
        "Entry must not contain URLs or hashtags"
    )


def main() -> None:
    validate_entry(ENTRY_LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
