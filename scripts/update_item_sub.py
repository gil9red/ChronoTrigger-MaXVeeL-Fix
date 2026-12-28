#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

TEXT: str = r"""
### DEBUG
# Для проверки в игре, используются определенные предметы, надетые
# на персонаже в конкретном сохранении
#     # NOTE: Оружие, в этом слоте это: Плазменная Пушка
#     MSG_ITEM_WEAPON_SUB_035,xxx
#     
#     # NOTE: Шлем, в этом слоте это: Железный Шлем
#     MSG_ITEM_HELMET_SUB_003,xxx
#     
#     # NOTE: Доспехи, в этом слоте это: Железный Костюм
#     MSG_ITEM_ARMOR_SUB_005,xxx
#     
#     # NOTE: Аксессуар, в этом слоте это: Прицел
#     MSG_ITEM_ACCSESARY_SUB_016,xxx
    
### FIX
# Для исправления описаний в игре

    # MSG_ITEM_ACCSESARY_SUB_043,Снижает HP врага до 1

    # MSG_ITEM_ACCSESARY_SUB_031,Шанс крита Масамунэ ↑
    # MSG_ITEM_ACCSESARY_SUB_040,Шанс крита ↑\Контратака 50%
    # MSG_ITEM_ACCSESARY_SUB_041,Шанс крита Масамунэ ↑\Расход MP 50%

    # MSG_ITEM_ACCSESARY_SUB_044,Контратака 25%\(кроме <ICON_LIGHT>)
    # MSG_ITEM_ACCSESARY_SUB_045,Контратака 25%\(кроме <ICON_WATER>)
    # MSG_ITEM_ACCSESARY_SUB_046,Контратака 25%\(кроме <ICON_FIRE>)
    # MSG_ITEM_ACCSESARY_SUB_047,Контратака 25%\(кроме <ICON_SHADOW>)
    # MSG_ITEM_ACCSESARY_SUB_048,Контратака 25%\(кроме физ. атак)

    # MSG_ITEM_ACCSESARY_SUB_026,Даёт технику:\Вечная Тьма
    # MSG_ITEM_ACCSESARY_SUB_027,Даёт технику:\Омега-Вспышка
    # MSG_ITEM_ACCSESARY_SUB_028,Даёт технику:\Вращающийся Удар
    # MSG_ITEM_ACCSESARY_SUB_029,Даёт технику:\Танец Пойозо
    # MSG_ITEM_ACCSESARY_SUB_030,Даёт технику:\Мастер Мунэ

    # MSG_ITEM_ACCSESARY_SUB_018,Контратака 50%
    # MSG_ITEM_ACCSESARY_SUB_019,Контратака 80%

    # MSG_ITEM_USEITEM_SUB_007,Полностью восполняет\HP и MP
    # MSG_ITEM_USEITEM_SUB_008,Полностью восполняет\MP
    # MSG_ITEM_USEITEM_SUB_009,Полностью восполняет\HP и MP всей группы

    # MSG_ITEM_USEITEM_SUB_017,Навсегда Сила +1
    # MSG_ITEM_USEITEM_SUB_018,Навсегда Магия +1
    # MSG_ITEM_USEITEM_SUB_019,Навсегда Скорость +1
    # 
    # MSG_ITEM_USEITEM_SUB_020,Немного лечит HP\(Арена)
    # MSG_ITEM_USEITEM_SUB_021,Атака техникой <ICON_FIRE>\(Арена)
    # MSG_ITEM_USEITEM_SUB_022,Атака техникой <ICON_WATER>\(Арена)
    # MSG_ITEM_USEITEM_SUB_023,Атака техникой <ICON_SHADOW>\(Арена)
    # MSG_ITEM_USEITEM_SUB_024,Атака техникой <ICON_LIGHT>\(Арена)
    # MSG_ITEM_USEITEM_SUB_025,Временно Сила +5\(Арена)
    # MSG_ITEM_USEITEM_SUB_026,Снижение урона\(Арена)
    # MSG_ITEM_USEITEM_SUB_027,Крит. урон ×4\(Арена)

    # MSG_ITEM_USEITEM_SUB_028,Восполняет 250 HP
    # MSG_ITEM_USEITEM_SUB_030,Восполняет 20 MP
    # MSG_ITEM_USEITEM_SUB_031,Восполняет 150 HP
    # MSG_ITEM_USEITEM_SUB_032,Восполняет 40 MP
    #  
    # MSG_ITEM_HELMET_SUB_017,Защита от Смятения
    # MSG_ITEM_HELMET_SUB_018,Защита от Блокировки
    # MSG_ITEM_HELMET_SUB_019,Защита от Стоп\и Замедления
    # 
    # MSG_ITEM_WEAPON_SUB_078,Урон растёт при\гибели союзников
    # 
    # MSG_ITEM_WEAPON_SUB_072,9999 урона при\критическом ударе    
    # MSG_ITEM_WEAPON_SUB_095,Эффект Остановки
    # MSG_ITEM_USEITEM_SUB_015,Эффект Барьера
    # MSG_ITEM_USEITEM_SUB_016,Эффект Щита
    # 
    # MSG_ITEM_USEITEM_SUB_010,Лечит статусы
    # MSG_ITEM_USEITEM_SUB_029,Лечит статусы
    # MSG_ITEM_WEAPON_SUB_024,Эффект Замедления
    # MSG_ITEM_WEAPON_SUB_026,Эффект Остановки
    # MSG_ITEM_WEAPON_SUB_041,Снижает HP\врага вдвое
    # MSG_ITEM_USEITEM_SUB_011,Воскрешает\поверженного\союзника
    # MSG_ITEM_USEITEM_SUB_012,Полностью\восполняет HP/MP\у точки сохранения
    # MSG_ITEM_WEAPON_SUB_039,Эффект Смятения
    # MSG_ITEM_WEAPON_SUB_071,Эффект Смятения
    # MSG_ITEM_WEAPON_SUB_091,Эффект Смятения

"""

ID_BY_MSG: dict[str, str] = dict()
for line in TEXT.splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue

    msg_id, msg = line.split(",", maxsplit=1)
    ID_BY_MSG[msg_id] = msg


FILE_CHARSET: str = "utf-8"


def _escape_line(text: str) -> str:
    return text.replace("\\", "\\\\")


localize_file = DIR_MSG / "item_sub.txt"
print(f"Process {localize_file}\n")

text: str = localize_file.read_text(FILE_CHARSET)

new_text: str = text
for msg_id, msg in ID_BY_MSG.items():
    print(f"{msg_id},{msg}")

    new_text = re.sub(
        f"{_escape_line(msg_id)},.+",
        f"{_escape_line(msg_id)},{_escape_line(msg)}",
        new_text,
    )

print()

if text != new_text:
    print("Modified!")

    with open(localize_file, "w", encoding=FILE_CHARSET) as f:
        f.write(new_text)

else:
    print("No changes!")
