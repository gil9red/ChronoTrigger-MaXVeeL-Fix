#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

IGNORED_FILE_NAMES: list[str] = []
IGNORED_WORDS: list[str] = [
    "FLD_CMES1_108",
    "FLD_CMES1_109",
    "FLD_COMU0_026",
    "FLD_CMES3_182",
    "FLD_MESK0_016",
    "FLD_QUES0_071",
]

for localize_file in DIR_MSG.glob("*.txt"):
    if localize_file.name in IGNORED_FILE_NAMES:
        continue

    items: list[str] = []

    text: str = localize_file.read_text(encoding="utf-8")
    for num, line in enumerate(text.splitlines(), start=1):
        if not line or any(ignore in line for ignore in IGNORED_WORDS):
            continue

        answers: list[str] = re.findall(r"<C\d>(.+?)</C\d>", line)
        too_long_answers: list[str] = [answer for answer in answers if len(answer) > 27]
        if too_long_answers:
            items.append(f"    Line {num:3}: {line}")
            for answer in too_long_answers:
                items.append(f"        ({len(answer)}): {answer}")

    if items:
        print(f"Found {localize_file}")
        print("\n".join(items))
        print()
