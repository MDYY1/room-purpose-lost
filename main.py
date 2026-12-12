#!/usr/bin/env python3
"""Funniest Error Message for Real Life: writes /output/entry.txt."""
from pathlib import Path

LINE = "E_ROOM_PURPOSE_LOST: purpose of entry not recorded; you are now opening the fridge for the third time."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()