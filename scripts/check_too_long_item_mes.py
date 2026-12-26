#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

for localize_file in DIR_MSG.glob("item_mes*.txt"):
    print(f"Process {localize_file}")

    text: str = localize_file.read_text(encoding="utf-8")
    for num, line in enumerate(text.splitlines(), 1):
        if len(line) <= 42:
            continue

        print(f"    Line {num:3} (size={len(line)}): {line}")
