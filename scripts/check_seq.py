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

IGNORED_FILE_NAMES: list[str] = ["extra.txt", "start.txt"]

for localize_file in DIR_MSG.glob("*.txt"):
    if localize_file.name in IGNORED_FILE_NAMES:
        print(f"Skip {localize_file}")
        continue

    print(f"Process {localize_file}")

    group_by_seq: dict[str, list[str]] = defaultdict(list)

    text: str = localize_file.read_text(encoding="utf-8")
    for line in text.splitlines():
        m = re.search(r"^(\w+)_(\d+),", line)
        if not m:
            continue

        group_by_seq[m.group(1)].append(m.group(2))

    if not group_by_seq:
        continue

    for name, seq in group_by_seq.items():
        assert len(seq) == len(set(seq)), f"{name}: duplicates in {seq}"

        seq_numbers: list[int] = list(map(int, seq))
        expected_seq_numbers: list[int] = list(
            range(seq_numbers[0], seq_numbers[-1] + 1)
        )
        assert (
            seq_numbers == expected_seq_numbers
        ), f"{name}: diff {[(v1, v2) for v1, v2 in zip(seq_numbers, expected_seq_numbers) if v1 != v2]}"
