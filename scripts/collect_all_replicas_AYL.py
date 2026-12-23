#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import logging
import sys

from pathlib import Path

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

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

for localize_file in DIR_MSG.glob("*.txt"):
    text: str = localize_file.read_text(encoding="utf-8")
    for line in text.splitlines():
        if "<NAME_AYL>:" in line:
            log.info(line)
