#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from collections import Counter
from pathlib import Path

JA_DIR = Path(
    r"C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\ChronoTrigger\out\Localize\ja"
)
RU_DIR = Path(
    r"C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\Localize\en"
)

TAG_RE: re.Pattern[str] = re.compile(r"<[^>]+>")
NAME_TAG_RE: re.Pattern[str] = re.compile(r"<(?:NAME|NICK)(?:_[A-Z0-9_]+)?>")
CYRILLIC_RE: re.Pattern[str] = re.compile(r"[а-яА-ЯёЁ]")

VALID_PREFIXES: tuple[str, ...] = (
    "<NAME>",
    "<NAME_",
    "<NICK_",
    "<BTN_",
    "<ICON_",
    "<S",
    "<C",
    "</C",
    "<PAGE>",
    "<WAIT>",
    "</WAIT>",
    "<AUTO_",
    "<CT>",
    "<SHARP>",
    "<NUMBER>",
    "<ITEM",
    "<TECH",
    "<MON",
)

type LineEntry = tuple[int, str]
type FileLines = dict[str, LineEntry]
type LocalizationData = dict[Path, FileLines]


def load_lines(folder: Path) -> LocalizationData:
    data: LocalizationData = {}
    for full_path in sorted(folder.rglob("*.txt")):
        rel_path: Path = full_path.relative_to(folder)
        lines: FileLines = {}
        with full_path.open("r", encoding="utf-8-sig") as f:
            for line_num, raw_line in enumerate(f, start=1):
                line: str = raw_line.rstrip("\r\n")
                if "," in line:
                    key, text = line.split(",", maxsplit=1)
                    lines[key] = (line_num, text)
        data[rel_path] = lines
    return data


def check_broken_tags(ru_data: LocalizationData) -> None:
    print("=== 1. ПРОВЕРКА СЛОМАННЫХ СКОБОК И ОПЕЧАТОК В ТЕГАХ (RU) ===")
    for rel_path, lines in ru_data.items():
        for key, (line_num, text) in lines.items():
            if text.count("<") != text.count(">"):
                print(f"[НЕПАРНЫЕ СКОБКИ] {rel_path}:{line_num} ({key}): {text}")

            for tag in TAG_RE.findall(text):
                if CYRILLIC_RE.search(tag):
                    print(
                        f"[КИРИЛЛИЦА В ТЕГЕ] {rel_path}:{line_num} ({key}): {tag} -> {text}"
                    )
                elif not tag.startswith(VALID_PREFIXES):
                    print(
                        f"[НЕИЗВЕСТНЫЙ ТЕГ] {rel_path}:{line_num} ({key}): {tag} -> {text}"
                    )


def check_name_tag_mismatches(
    ja_data: LocalizationData, ru_data: LocalizationData
) -> None:
    print("\n=== 2. СВЕРКА NAME_* И NICK_* МЕЖДУ JA И RU ===")
    for rel_path, ru_lines in ru_data.items():
        ja_lines: FileLines | None = ja_data.get(rel_path)
        if ja_lines is None:
            continue

        for key, (line_num, ru_text) in ru_lines.items():
            ja_entry: LineEntry | None = ja_lines.get(key)
            if ja_entry is None:
                continue

            _, ja_text = ja_entry
            ja_names: Counter[str] = Counter(NAME_TAG_RE.findall(ja_text))
            ru_names: Counter[str] = Counter(NAME_TAG_RE.findall(ru_text))

            if ja_names != ru_names:
                print(f"[РАСХОЖДЕНИЕ ТЕГОВ] {rel_path}:{line_num} ({key})")
                print(f"  JA: {dict(ja_names)} | {ja_text}")
                print(f"  RU: {dict(ru_names)} | {ru_text}")


def main() -> None:
    ja_data: LocalizationData = load_lines(JA_DIR)
    ru_data: LocalizationData = load_lines(RU_DIR)

    check_broken_tags(ru_data)
    check_name_tag_mismatches(ja_data, ru_data)


if __name__ == "__main__":
    main()
