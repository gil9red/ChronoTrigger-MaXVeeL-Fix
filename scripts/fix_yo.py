#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

# 1. Однозначные слова (не зависят от контекста, можно менять по границам слов)
UNAMBIGUOUS_WORDS: dict[str, str] = {
    "живет": "живёт",
    "зеленые": "зелёные",
    "зеленая": "зелёная",
    "возбужденном": "возбуждённом",
    "далекого": "далёкого",
    "времен": "времён",
    "пришел": "пришёл",
    "нашел": "нашёл",
    "пьешь": "пьёшь",
    "идет": "идёт",
    "пьем": "пьём",
    "врешь": "врёшь",
    "найдешь": "найдёшь",
    "черт": "чёрт",
    "днем": "днём",
    "приведет": "приведёт",
    "вернемся": "вернёмся",
    "серьезные": "серьёзные",
    "темная": "тёмная",
    "темную": "тёмную",
    "темные": "тёмные",
    "темной": "тёмной",
    "темными": "тёмными",
    "пойдете": "пойдёте",
    "моем": "моём",
    "убьем": "убьём",
    "ждем": "ждём",
    "займет": "займёт",
    "начнется": "начнётся",
    "тяжелый": "тяжёлый",
    "силен": "силён",
    "спасете": "спасёте",
    "легкий": "лёгкий",
    "придется": "придётся",
    "жестко": "жёстко",
    "жесткой": "жёсткой",
    "произойдет": "произойдёт",
    "придет": "придёт",
    "отнесем": "отнесём",
    "сведет": "сведёт",
    "счеты": "счёты",
    "воспрещен": "воспрещён",
    "ведет": "ведёт",
    "шатер": "шатёр",
    "просветленные": "просветлённые",
    "желтая": "жёлтая",
    "спасет": "спасёт",
    "ждет": "ждёт",
    "создает": "создаёт",
    "имен": "имён",
    "своем": "своём",
    "мое": "моё",
    "отберет": "отберёт",
    "намеков": "намёков",
    "сдаетесь": "сдаётесь",
    "вернется": "вернётся",
    "мимолетный": "мимолётный",
    "веселое": "весёлое",
    "веселой": "весёлой",
    "упадешь": "упадёшь",
    "поймешь": "поймёшь",
    "побьете": "побьёте",
    "свел": "свёл",
    "разберешься": "разберёшься",
    "уйдешь": "уйдёшь",
    "рожден": "рождён",
    "зашел": "зашёл",
    "смеетесь": "смеётесь",
    "придешь": "придёшь",
    "найдете": "найдёте",
    "насчет": "насчёт",
    "грез": "грёз",
    "запрещен": "запрещён",
    "ребенок": "ребёнок",
    "твердой": "твёрдой",
    "заключенной": "заключённой",
    "наделенный": "наделённый",
    "наделенная": "наделённая",
    "тяжелые": "тяжёлые",
    "освященные": "освящённые",
    "огнем": "огнём",
    "орленок": "орлёнок",
    "щелочь": "щёлочь",
}

# 2. Контекстные фразы (для слов вроде все/всё, чем/чём, в нем/нём, ее/её и точечных багов)
CONTEXT_REPLACEMENTS: list[tuple[str, str]] = [
    ("Eё", "Её"),  # Латинская E -> кириллическая Е
    ("В нем не так жарко", "В нём не так жарко"),
    ("О чем ты говоришь?", "О чём ты говоришь?"),
    ("В чем дело?", "В чём дело?"),
    ("О чем вы говорите?", "О чём вы говорите?"),
    ("но все же легенда", "но всё же легенда"),
    ("выйдет еще один", "выйдет ещё один"),
    ("ее сила — огонь", "её сила — огонь"),
    ("Всё... все в порядке?", "Всё... всё в порядке?"),
    ("ее Величество", "её Величество"),
    ("ее кулон светится", "её кулон светится"),
    ("во всем мире", "во всём мире"),
    ("все будет в порядке!", "всё будет в порядке!"),
]


def preserve_case(source: str, target: str) -> str:
    if source.isupper():
        return target.upper()
    if source[0].isupper():
        return target[0].upper() + target[1:]
    return target


WORD_PATTERN: re.Pattern[str] = re.compile(
    r"\b(" + "|".join(re.escape(w) for w in UNAMBIGUOUS_WORDS) + r")\b",
    flags=re.IGNORECASE,
)

FILE_CHARSET: str = "utf-8"


def replace_word(match: re.Match[str]) -> str:
    found: str = match.group(0)
    replacement: str = UNAMBIGUOUS_WORDS[found.lower()]
    return preserve_case(found, replacement)


def process_text(text: str) -> str:
    # Сначала контекстные замены и латинская E
    for old, new in CONTEXT_REPLACEMENTS:
        text = text.replace(old, new)
    # Затем однозначные слова с сохранением регистра
    return WORD_PATTERN.sub(replace_word, text)


def main() -> None:
    changed_files: int = 0
    changed_lines: int = 0

    for localize_file in DIR_MSG.glob("*.txt"):
        text: str = localize_file.read_text(FILE_CHARSET)

        file_modified: bool = False
        new_lines: list[str] = []
        for line_num, line in enumerate(text.splitlines(keepends=True), start=1):
            new_line = process_text(line)
            if new_line != line:
                file_modified = True
                changed_lines += 1
                print(f"[{localize_file.name}:{line_num}]")
                print(f"  - {line.rstrip('\n\r')}")
                print(f"  + {new_line.rstrip('\n\r')}")

            new_lines.append(new_line)

        if file_modified:
            changed_files += 1
            localize_file.write_text(
                "".join(new_lines),
                encoding=FILE_CHARSET,
            )

    print(f"\nГотово! Изменено файлов: {changed_files}, строк: {changed_lines}.")


if __name__ == "__main__":
    main()
