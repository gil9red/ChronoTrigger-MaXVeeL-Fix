#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import logging
import subprocess
import sys

from pathlib import Path

DIR: Path = Path(__file__).parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

LOG_FILE: Path = Path(__file__).with_suffix(".log")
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

first_commit: str = (
    subprocess.check_output(
        ["git", "log", "--reverse", "--format=%H", "--", TARGET_DIR],
        text=True,
    )
    .splitlines()[0]
    .strip()
)

initial_files: list[str] = subprocess.check_output(
    ["git", "ls-tree", "-r", "--name-only", first_commit, "--", TARGET_DIR],
    text=True,
).splitlines()

total_replicas: int = 0
changed_replicas: int = 0

for filepath in initial_files:
    log.info(f"File: {filepath}")

    old_lines: list[str] = subprocess.check_output(
        ["git", "show", f"{first_commit}:{filepath}"],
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

    for num, (old_line, new_line) in enumerate(zip(old_lines, new_lines), 1):
        if not old_line.strip() and not new_line.strip():
            continue

        total_replicas += 1
        if old_line != new_line:
            log.info(f"{num}. {old_line!r}\n{num}. {new_line!r}\n")
            changed_replicas += 1

percent: float = (changed_replicas / total_replicas * 100) if total_replicas else 0
log.info("")
log.info(f"Всего реплик: {total_replicas}")
log.info(f"Отредактировано реплик: {changed_replicas}")
log.info(f"Процент редактуры: {percent:.2f}%")
