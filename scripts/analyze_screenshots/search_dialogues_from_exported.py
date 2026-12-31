#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import json
import re
from collections import defaultdict

from pathlib import Path

from rapidfuzz import process, fuzz

DIR: Path = Path(__file__).parent
DIR_MSG: Path = DIR.parent.parent / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")


PATH_DIALOGUES: Path = DIR / "dialogues.json"
DIALOGUES: dict[str, str] = json.loads(PATH_DIALOGUES.read_text(encoding="utf-8"))


# Подстановка тегов под стандартные имена, чтобы текст со скрина совпадал с базой
TAG_REPLACEMENTS: dict[str, str] = {
    "<NAME_CRO>": "Кроно",
    "<NICK_CRO>": "Кроно",
    "<NAME_MAR>": "Марл",
    "<NAME_LUC>": "Лукка",
    "<NAME_ROB>": "Робо",
    "<NAME_FRO>": "Фрог",
    "<NAME_AYL>": "Айла",
    "<NAME_MAG>": "Магус",
    "<NAME_SIL>": "Эпоха",
}


def normalize_game_text(text: str) -> str:
    for tag, name in TAG_REPLACEMENTS.items():
        text = text.replace(tag, name)
    # Убираем остальные служебные теги (<CT>, <S10>, <WAIT>08</WAIT> и т.д.)
    text = re.sub(r"<[^>]+>", " ", text)
    # Заменяем игровые переносы строк на обычные пробелы
    text = text.replace("\\", " ").replace("\n", " ")
    return " ".join(text.split()).lower()


def build_index(msg_dir: Path) -> list[dict]:
    records = []
    for txt_file in sorted(msg_dir.glob("*.txt")):
        with txt_file.open(mode="r", encoding="utf-8-sig") as f:
            for line_num, raw_line in enumerate(f, start=1):
                line = raw_line.rstrip("\r\n")
                if not line:
                    continue

                # Разделяем ключ и значение (если в файле формат КЛЮЧ,Текст)
                if "," in line and re.match(r"^[A-Z0-9_]+,", line):
                    key, val = line.split(",", 1)
                else:
                    key, val = f"LINE_{line_num}", line

                # Разбиваем по <PAGE>, так как на скриншоте видна только одна страница диалога
                for page_idx, page_text in enumerate(val.split("<PAGE>")):
                    norm = normalize_game_text(page_text)
                    if len(norm) >= 4:
                        records.append(
                            {
                                "file": txt_file.name,
                                "line_num": line_num,
                                "key": key,
                                "raw_line": line,
                                "page_text": page_text.strip("\\"),
                                "norm": norm,
                            }
                        )
    return records


def find_best_match(
    ocr_raw_text: str,
    records: list[dict],
    score_cutoff: int = 75,
) -> list[dict]:
    query = normalize_game_text(ocr_raw_text)
    if not query:
        return []

    choices = [r["norm"] for r in records]

    # extract возвращает топ-3 совпадения; WRatio хорошо балансирует между полным и частичным совпадением
    matches = process.extract(
        query,
        choices,
        scorer=fuzz.WRatio,
        limit=3,
        score_cutoff=score_cutoff,
    )

    results = []
    for _, score, idx in matches:
        item = records[idx].copy()
        item["score"] = round(score, 1)
        results.append(item)
    return results


# TODO: Выбрасывать из поиска файлы, которые не относятся к диалогам
INDEX = build_index(DIR_MSG)

PATH_DIALOGUES_WITH_ID: Path = PATH_DIALOGUES.parent / f"{PATH_DIALOGUES.name}-id.json"
PATH_DIALOGUES_ONLY_TEXT: Path = (
    PATH_DIALOGUES.parent / f"{PATH_DIALOGUES.name}-only-text.txt"
)

file_by_dialogues: dict[str, list[str]] = defaultdict(list)
all_dialogues: set[str] = set()

for file_name, dialogue in DIALOGUES.items():
    print(f"{file_name!r}: {dialogue!r}:")

    found = find_best_match(dialogue, INDEX, score_cutoff=90)
    for hit in found:
        raw_line: str = hit["raw_line"]

        print(f"[{hit['score']}%] {hit['file']}:{hit['line_num']} ({hit['key']})")
        print(f"   В файле: {raw_line}\n")

        file_by_dialogues[file_name].append(raw_line)
        all_dialogues.add(raw_line)

    print()

PATH_DIALOGUES_WITH_ID.write_text(
    json.dumps(file_by_dialogues, ensure_ascii=False, indent=4),
    encoding="utf-8",
)
PATH_DIALOGUES_ONLY_TEXT.write_text(
    "\n".join(sorted(all_dialogues)),
    encoding="utf-8",
)
