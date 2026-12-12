"""Funniest Error Message for Real Life: writes the line to /output/entry.txt."""
import pathlib

TEXT = "E_ROOM_PURPOSE_LOST: purpose of entry not recorded; you are now opening the fridge for the third time."


def write_entry() -> None:
    target = pathlib.Path("/output")
    target.mkdir(exist_ok=True, parents=True)
    (target / "entry.txt").write_text(TEXT, encoding="utf-8")


write_entry()