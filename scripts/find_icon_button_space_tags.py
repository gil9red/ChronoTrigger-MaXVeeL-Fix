#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR_MSG: Path = Path(r"C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\ChronoTrigger\out\Localize")
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

for localize_dir in DIR_MSG.glob(r"*\msg"):
    print(f"Process {localize_dir}")

    icon_tags: set[str] = set()

    for localize_file in localize_dir.glob(r"*.txt"):
        text: str = localize_file.read_text(encoding="utf-8")
        icon_tags.update(
            m.group(0)
            for m in re.finditer(r"<(BTN|ICON)_\w+>|<S\d+>", text)
        )

    print(", ".join(sorted(icon_tags)))
    print()
