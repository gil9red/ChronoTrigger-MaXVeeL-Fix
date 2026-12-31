#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent
DIR_MSG: Path = DIR.parent.parent / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")


def _escape_line(text: str) -> str:
    return text.replace("\\", "\\\\")


def update_replicas(replicas: dict[str, str], file_charset: str = "utf-8") -> None:
    for localize_file in DIR_MSG.glob("*.txt"):
        text: str = localize_file.read_text(file_charset)

        new_text: str = text
        for msg_id, msg in replicas.items():
            # TODO: Разделять бы изменения файлов с консоли и ПК
            # if "_pad" not in localize_file.name and "<BTN_" in

            new_text = re.sub(
                f"{_escape_line(msg_id)},.+",
                f"{_escape_line(msg_id)},{_escape_line(msg)}",
                new_text,
            )

        if text != new_text:
            print(f"Modified {localize_file}")

            with open(localize_file, "w", encoding=file_charset) as f:
                f.write(new_text)
