#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"



import re
from pathlib import Path

TEXT: str = r"""


1/4. FLD_MESK4_017<PAGE>\Кеничи Ниши: Чувак, это был долгий путь.\Мой первый седой волос появился во время работы над\этой игрой. И похудел я тоже.<PAGE>\2/4. FLD_MESK4_019<PAGE>\Шиничиро Оканива: Я даже не помню, когда последний раз\стригся. Посмотрите, какие длинные! Надо бы сходить к\парикмахеру.<PAGE>\3/4. FLD_MESK4_020<PAGE>\Отличная работа! Вы достигли самой сложной концовки!\Это комната разработчиков Chrono Trigger.\Прогуляйтесь и послушайте, что команда хочет вам сказать!<PAGE>\Кейзо Кокубо: Надеюсь, вы и все, кто работал над игрой,\извлекли из неё что-то важное и будете расти и процветать,\что бы ни готовило будущее.<PAGE>\Возвращайтесь ко мне, когда закончите обход.


"""

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

replicas: dict[str, str] = dict()
for replica in re.split(r"\d+/\d+\. ", TEXT):
    replica = replica.strip()
    if not replica:
        continue

    replica = replica.removesuffix("<PAGE>\\")

    msg_id, msg = replica.split("<PAGE>\\", maxsplit=1)
    replicas[msg_id] = msg
    print(f"{msg_id},{msg}")

print()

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
