#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import logging
import subprocess
import sys

from pathlib import Path


def pretty_number(n: int) -> str:
    return f"{n:_}".replace("_", " ")


CURRENT_FILE: Path = Path(__file__)
DIR: Path = CURRENT_FILE.parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

LOG_FILE: Path = CURRENT_FILE.parent / f"{CURRENT_FILE.name}.log"
LOG_FILE.unlink(missing_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(sys.stdout),
    ],
)

log = logging.getLogger(__name__)

TARGET_DIR: Path = DIR_MSG

first_commit_hash: str = (
    subprocess.check_output(
        ["git", "log", "--reverse", "--format=%H", "--", TARGET_DIR],
        text=True,
    )
    .splitlines()[0]
    .strip()
)

initial_files: list[str] = subprocess.check_output(
    ["git", "ls-tree", "-r", "--name-only", first_commit_hash, "--", TARGET_DIR],
    text=True,
).splitlines()

total_lines: int = 0
changed_lines: int = 0

for filepath in initial_files:
    log.info(f"File: {filepath}")

    old_lines: list[str] = subprocess.check_output(
        ["git", "show", f"{first_commit_hash}:{filepath}"],
        text=True,
        encoding="utf-8",
        errors="ignore",
    ).splitlines()
    new_lines: list[str] = subprocess.check_output(
        ["git", "show", f"HEAD:{filepath}"],
        text=True,
        encoding="utf-8",
        errors="ignore",
    ).splitlines()

    for num, (old_line, new_line) in enumerate(zip(old_lines, new_lines), start=1):
        if not old_line.strip() and not new_line.strip():
            continue

        total_lines += 1
        if old_line != new_line:
            log.info(f"{num}. -'{old_line}'\n{num}. +'{new_line}'\n")
            changed_lines += 1

percent: float = (changed_lines / total_lines * 100) if total_lines else 0
log.info("")
log.info(f"Всего строк: {pretty_number(total_lines)}")
log.info(f"Отредактировано строк: {pretty_number(changed_lines)}")
log.info(f"Процент редактуры: {percent:.2f}%")
