#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import subprocess
from pathlib import Path

CURRENT_FILE: Path = Path(__file__)
DIR: Path = CURRENT_FILE.parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

lines: list[str] = (
    subprocess.check_output(
        ["git", "diff", "-U0", "HEAD", "--", DIR_MSG],
        text=True,
    )
    .strip()
    .splitlines()
)
lines = [
    line
    for line in lines
    if line.startswith(("-", "+")) and not line.startswith(("---", "+++"))
]

file_diff: Path = CURRENT_FILE.parent / f"{CURRENT_FILE.name}-diff.txt"
file_diff.write_text("\n".join(lines), encoding="utf-8")

file_added: Path = CURRENT_FILE.parent / f"{CURRENT_FILE.name}-added.txt"
file_added.write_text(
    "\n".join(line[1:] for line in lines if line.startswith("+")),
    encoding="utf-8",
)
