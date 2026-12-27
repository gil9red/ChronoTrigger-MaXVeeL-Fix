#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

IGNORED_FILE_NAMES: list[str] = ["ex_montec.txt"]
IGNORED_WORDS: list[str] = []

for localize_file in DIR_MSG.glob("*.txt"):
    if localize_file.name in IGNORED_FILE_NAMES:
        continue

    items: list[str] = []

    text: str = localize_file.read_text(encoding="utf-8")
    for num, line in enumerate(text.splitlines(), start=1):
        if not line or any(ignore in line for ignore in IGNORED_WORDS):
            continue

        if (
            re.search(r"\S\\ \S", line)
            or re.search(r"\S \\\S", line)
            or re.search(r"\S \\ \S", line)
        ):
            items.append(f"    Line {num:3}: {line}")

    if items:
        print(f"Found {localize_file}")
        print("\n".join(items))
        print()
