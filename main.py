# SPDX-License-Identifier: MIT
"""The Printer's Defence entry: one family-friendly line, 1-200 chars.

The printer speaks for itself: it warned everyone for days, the tray was
empty, and the 80-page job arrived five minutes before the deadline.
"""
import os
from pathlib import Path

TEXT = (
    "In my defence, I blinked amber since Tuesday, Tray 2 sat empty, and "
    "you sent 80 pages five minutes before the deadline — I print paper, "
    "I don't perform miracles."
)


def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate: 1-200 chars, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("gate: exactly one non-blank line")
    return text


def main():
    text = validate(TEXT)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_text(encoding="utf-8") != text:
        raise RuntimeError("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
