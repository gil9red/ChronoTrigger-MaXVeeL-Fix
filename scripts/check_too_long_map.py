#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

localize_file = DIR_MSG / "map.txt"
print(f"Process {localize_file}")

IGNORED: list[str] = [
    "Цитадель Повелителя демонов",
    "Подземелье Купола Аррис",
    "Заброшенная канализация",
    "Затер. Святилище (Древность)",
    "Затер. Святилище (Ср. века)",
    "Вихрь Измерений (Древность)",
    "Вихрь Измерений (Настоящее)",
    "Вихрь Измерений (Будущее)",
]

text: str = localize_file.read_text(encoding="utf-8")
for num, line in enumerate(text.splitlines(), start=1):
    _, name = line.split(",", maxsplit=1)

    # TODO: 22 символа с учетом строки с широкими символами
    if len(name) <= 22 or name in IGNORED:
        continue

    print(f"    Line {num:3} (size={len(name)}): {name}")
