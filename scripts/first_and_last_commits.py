#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import subprocess
from datetime import datetime

from pathlib import Path

DIR: Path = Path(__file__).parent.parent


def get_commit_dates(repo_path: Path = DIR) -> tuple[datetime, datetime]:
    result = subprocess.run(
        ["git", "-C", repo_path, "log", "--format=%ad", "--date=iso-strict"],
        capture_output=True,
        text=True,
        check=True,
    )

    dates: list[str] = result.stdout.strip().splitlines()
    if not dates:
        raise ValueError("В репозитории нет коммитов")

    last_date: datetime = datetime.fromisoformat(dates[0])
    first_date: datetime = datetime.fromisoformat(dates[-1])
    return first_date, last_date


if __name__ == "__main__":
    first, last = get_commit_dates()
    print(f"Первый коммит:    {first:%d.%m.%Y %H:%M:%S}")
    print(f"Последний коммит: {last:%d.%m.%Y %H:%M:%S}")
    # Первый коммит:    14.12.2026 17:34:30
    # Последний коммит: 28.12.2026 21:37:38
