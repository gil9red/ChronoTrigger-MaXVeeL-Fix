#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"



import re
from pathlib import Path

TEXT: str = r"""

ID строки	Японский оригинал	Перевод на русский
FLD_CMES0_022	<NAME_AYL>「……。<PAGE>\<NICK_CRO>……　元気……。	<NAME_AYL>: ...<PAGE>\<NICK_CRO>... держись...
FLD_CMES0_027	<NAME_AYL>「……。	<NAME_AYL>: ...
FLD_CMES0_031	<NAME_AYL>「コレ！　<NICK_CRO>の人形！\<NAME_AYL>　ちょっと　かりるぞ！	<NAME_AYL>: Это! Кукла <NICK_CRO>!\<NAME_AYL> ненадолго одолжит!

"""

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

replicas: dict[str, str] = dict()
for line in TEXT.splitlines():
    line = line.strip()
    if not line:
        continue

    parts: list[str] = line.split("\t")
    if len(parts) != 3:
        continue

    msg_id, _, ru_msg = parts
    if not re.search(r"^[A-Z0-9_]+$", msg_id):
        continue

    replicas[msg_id] = ru_msg
    print(f"{msg_id},{ru_msg}")

print()

# TODO: Общая логика с другим скриптом
FILE_CHARSET: str = "utf-8"

for localize_file in DIR_MSG.glob("*.txt"):
    print(f"Process {localize_file}")

    text: str = localize_file.read_text(FILE_CHARSET)

    new_text: str = text
    for msg_id, msg in replicas.items():
        new_text = re.sub(
            rf'{msg_id},.+',
            f"{msg_id},{msg}",
            new_text,
        )

    if text != new_text:
        print("    Modified!")

        with open(localize_file, "w", encoding=FILE_CHARSET) as f:
            f.write(new_text)
