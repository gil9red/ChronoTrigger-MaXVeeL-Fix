#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

localize_file = DIR_MSG / "item_sub.txt"
print(f"Process {localize_file}\n")

IGNORED_WORDS: list[str] = [
    "Заглушка",
    "MSG_ITEM_WEAPON_SUB_078",
    "MSG_ITEM_ARMOR_SUB_017",
    "MSG_ITEM_ARMOR_SUB_020",
    "MSG_ITEM_ARMOR_SUB_038",
    "MSG_ITEM_HELMET_SUB_011",
    "MSG_ITEM_HELMET_SUB_014",
    "MSG_ITEM_HELMET_SUB_020",
    "MSG_ITEM_HELMET_SUB_027",
    "MSG_ITEM_HELMET_SUB_028",
    "MSG_ITEM_ACCSESARY_SUB_006",
    "MSG_ITEM_USEITEM_SUB_019",
    "MSG_ITEM_USEITEM_SUB_007",
    "MSG_ITEM_USEITEM_SUB_008",
    "MSG_ITEM_USEITEM_SUB_009",
    "MSG_ITEM_HELMET_SUB_018",
    "MSG_ITEM_ACCSESARY_SUB_020",
    "MSG_ITEM_ACCSESARY_SUB_043",
    "MSG_ITEM_ACCSESARY_SUB_031",
    "MSG_ITEM_ACCSESARY_SUB_041",
    "MSG_ITEM_ACCSESARY_SUB_016",
    # NOTE: Отладочные строки нужно убрать
    # "MSG_ITEM_WEAPON_SUB_035",
    # "MSG_ITEM_HELMET_SUB_003",
    # "MSG_ITEM_ARMOR_SUB_005",
    # "MSG_ITEM_ACCSESARY_SUB_016",
]

text: str = localize_file.read_text(encoding="utf-8")
for num, line in enumerate(text.splitlines(), start=1):
    if not line or any(ignore in line for ignore in IGNORED_WORDS):
        continue

    _, description = line.split(",", maxsplit=1)
    if not description:
        continue

    description = re.sub(r"<ICON_\w+>", "XX", description)

    items: list[str] = []
    for part in description.split("\\"):
        if len(part) <= 18:
            continue

        items.append(part)

    if items:
        print(line)

        for item in items:
            print(f"    (size={len(item)}): {item}")
