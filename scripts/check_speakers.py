#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from collections import defaultdict
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

# Ищем имя спикера в начале текста после ключа: KEY,Имя: текст
SPEAKER_RE: re.Pattern[str] = re.compile(r"^(?:FLD|MSG)_[A-Z0-9_]+,([^:\\<.]{1,35}):\s")


def main() -> None:
    speakers: dict[str, list[str]] = defaultdict(list)

    for file_path in sorted(DIR_MSG.glob("*.txt")):
        if file_path.name in [
            "debug_evt.txt",
            "debug_map.txt",
            "ex_itemget.txt",
            "item_sub.txt",
        ]:
            continue

        text: str = file_path.read_text(encoding="utf-8-sig")
        for line_num, raw_line in enumerate(text.splitlines(), start=1):
            match = SPEAKER_RE.match(raw_line)
            if match:
                speaker = match.group(1)
                speakers[speaker].append(f"{file_path.name}:{line_num}")

    speaker_width: int = len(max(speakers.keys(), key=len))

    print(f"Всего уникальных спикеров: {len(speakers)}\n")
    for speaker in sorted(speakers.keys(), key=str.lower):
        refs = speakers[speaker]
        sample = ", ".join(refs[:5])
        more = f" ... (+{len(refs) - 5})" if len(refs) > 5 else ""
        print(f"{speaker:<{speaker_width}} | {len(refs):>3} шт. | {sample}{more}")


if __name__ == "__main__":
    main()
