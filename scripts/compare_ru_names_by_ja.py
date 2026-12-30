#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"

import re
from collections import defaultdict
from pathlib import Path

RU_DIR: Path = Path(
    r"C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\Localize\en\msg"
)
JA_DIR: Path = Path(
    r"C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\ChronoTrigger\out\Localize\ja\msg"
)

FILES: set[str] = {
    # Монстры
    "ex_mon.txt",
    "monster.txt",
    "sfc_mon.txt",
    # Места
    "map.txt",
    "w_map.txt",
    # Техники
    "tech.txt",
    "sfc_tec.txt",
}
KEYED: set[str] = {"ex_mon.txt", "map.txt"}
NAME_WIDTH: int = len(max(FILES, key=len))

IGNORE_JA: set[str] = {"", "???", "Dummy", "ダミー", "空き"}
IGNORE_RU: set[str] = {"", "???", "Dummy", "Макет", "Пусто"}

SKIP_JA: set[str] = {"ジャリー", "魔王", "恐竜人", "魔王のしもべ"}


def read_lines(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8-sig") as f:
        return [line.rstrip("\r\n") for line in f]


def extract_value(line: str, is_keyed: bool) -> str:
    if is_keyed and "," in line:
        return line.split(",", maxsplit=1)[1].strip()
    return line.strip()


def main() -> None:
    grouped: dict[str, dict[str, set[tuple[str, int]]]] = defaultdict(
        lambda: defaultdict(set)
    )

    for fname in FILES:
        ru_lines: list[str] = read_lines(RU_DIR / fname)
        ja_lines: list[str] = read_lines(JA_DIR / fname)
        is_keyed: bool = fname in KEYED

        for num, (ru_raw_line, ja_raw_line) in enumerate(
            zip(ru_lines, ja_lines),
            start=1,
        ):
            ja_val: str = extract_value(ja_raw_line, is_keyed)
            ru_val: str = extract_value(ru_raw_line, is_keyed)
            if (
                ja_val not in IGNORE_JA
                and ja_val not in SKIP_JA
                and ru_val not in IGNORE_RU
                and ru_val
            ):
                grouped[ja_val][fname].add((ru_val, num))

    diffs: int = 0
    for ja_name, file_map in grouped.items():
        if len(file_map) < 2:
            continue

        all_variants: set[str] = set()
        for names in file_map.values():
            for name, _ in names:
                all_variants.add(name)

        if len({v.lower() for v in all_variants}) < 2:
            continue

        diffs += 1
        print(
            f"\n[{ja_name}] regex: '{'|'.join(re.escape(item) for item in all_variants)}'"
        )
        for fname in FILES:
            if fname not in file_map:
                continue

            found: list[str] = [
                f"{name} (l:{line})"
                for name, line in sorted(file_map[fname], key=lambda item: item[1])
            ]
            print(f"  {fname:<{NAME_WIDTH}} : {', '.join(found)}")

    print(f"\nГотово! Найдено расхождений по смыслу: {diffs}")


if __name__ == "__main__":
    main()
