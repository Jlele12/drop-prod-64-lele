#!/usr/bin/env python3
"""Entry for Drop It Like It's Prod (u-cukimbekk-drop-it-like-it-s-prod-97590611).

Writes one line (max 200 characters) about prod deployments to /output/entry.txt.
No network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
from pathlib import Path

LINE = """Dropping to prod is just shipping with feelings: we push on Friday, the pager sings the theme song, and rollback is our most-practiced feature."""


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    entry_path = out / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    print(text, f"({len(text)} chars)")


if __name__ == "__main__":
    main()
