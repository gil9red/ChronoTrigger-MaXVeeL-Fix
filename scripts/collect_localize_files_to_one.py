#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

SKIP_FILES: list[str] = [
    "debug_evt.txt",
    "debug_map.txt",
    "endroll1.txt",
    "endroll2.txt",
    "staf.txt",
    "system.txt",
    "opemanual.txt",
    "cloud_save.txt",
    "resolution.txt",
    "sfc_btl.txt",
    "small.txt",
]

PATH_ALL_LOCALIZE: Path = DIR / "all_localize.txt"

print(f"Collecting localized files to: {PATH_ALL_LOCALIZE}")
with PATH_ALL_LOCALIZE.open(mode="w", encoding="utf-8") as f:
    for localize_file in DIR_MSG.glob("*.txt"):
        if localize_file.name in SKIP_FILES:
            continue

        f.write(f"# File '{localize_file.name}'\n")
        f.write(localize_file.read_text(encoding="utf-8"))
        f.write("\n\n")
