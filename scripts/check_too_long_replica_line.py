#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

SKIP_MSG_ID: list[str] = [
    "MSG_TUTO_HELP_10",
    "FLD_MSG04_029",
    "FLD_MSG03_000",
    "FLD_MSG03_003",
    "FLD_MSG03_007",
    "FLD_MSG03_025",
    "FLD_MSG03_046",
    "FLD_MSG03_119",
    "FLD_MSG03_188",
    "FLD_MSG03_192",
    "FLD_MSG03_225",
    "FLD_MSG02_084",
    "FLD_MSG01_049",
    "FLD_MSG01_059",
    "FLD_MSG02_010",
    "FLD_MSG01_018",
    "FLD_MSG01_001",
    "FLD_MEST4_145",
    "FLD_MEST4_153",
    "FLD_MEST4_157",
    "FLD_MEST4_162",
    "FLD_MEST4_235",
    "FLD_MEST5_007",
    "FLD_MEST4_228",
    "FLD_MEST3_148",
    "FLD_MEST2_072",
    "FLD_MEST2_089",
    "FLD_MEST2_159",
    "FLD_MESS0_044",
    "FLD_MESS0_040",
    "FLD_MEST0_252",
    "FLD_MEST0_234",
    "FLD_MEST0_094",
    "FLD_MEST0_121",
    "FLD_MESK0_043",
    "FLD_MESK0_120",
    "FLD_MEST0_122",
    "FLD_MEST0_126",
    "FLD_MEST0_151",
    "FLD_MEST1_005",
    "FLD_CMES0_049",
    "FLD_MEST0_242",
    "FLD_MEST0_253",
    "FLD_MEST0_212",
    "FLD_MEST0_216",
    "FLD_MEST0_225",
    "FLD_MEST0_222",
    "FLD_MEST0_189",
    "FLD_MEST0_195",
    "FLD_MEST0_156",
    "FLD_MEST0_109",
    "FLD_MEST0_016",
    "FLD_MEST0_031",
    "FLD_MEST0_040",
    "FLD_MEST0_046",
    "FLD_MEST0_076",
    "FLD_MESK4_058",
    "FLD_MESK4_064",
    "FLD_MESK4_044",
    "FLD_MESK4_020",
    "FLD_MESK2_131",
    "FLD_MESK3_005",
    "FLD_MESK3_066",
    "FLD_MESK2_115",
    "FLD_MESK2_016",
    "FLD_MESK2_001",
    "FLD_MESK2_005",
    "FLD_MESK2_007",
    "FLD_MESK0_163",
    "FLD_MESK0_190",
    "FLD_MESK1_188",
    "FLD_MESK0_025",
    "FLD_MESI0_161",
    "FLD_MESI0_094",
    "FLD_MESI0_113",
    "FLD_MESI0_034",
    "FLD_MESI0_070",
    "FLD_MESI0_073",
    "FLD_MESI0_024",
    "FLD_MESI0_016",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
    "XXX",
]

for localize_file in DIR_MSG.glob("*.txt"):
    if localize_file.name in ["system.txt", "start.txt"]:
        continue

    print(f"Process {localize_file}")

    text: str = localize_file.read_text(encoding="utf-8")
    for raw_line in text.splitlines():
        if any(msg_id in raw_line for msg_id in SKIP_MSG_ID):
            continue

        line: str = raw_line
        m = re.search(r"^\w+,(.+)$", line)
        if not m:
            continue

        line = m.group(1)
        line = re.sub(r"<NAME_\w+>", "HUMAN", line)
        line = re.sub(r"<CT>|<WAIT>.+?</WAIT>|<AUTO_END>|<AUTO_PAGE>|<PAGE>", "", line)

        for line_part in line.split("\\"):
            kind_by_problem: dict[str, str] = dict()

            for name, layout in [
                (
                    "gamepad",
                    {
                        "<BTN_CONF>": "[ A ]",
                        "<BTN_DASH>": "[ B ]",
                        "<BTN_L>": "[ LB ]",
                        "<BTN_MENU>": "[ Y ]",
                        "<BTN_R>": "[ RB ]",
                        "<BTN_WARP>": "[ X ]",
                    },
                ),
                (
                    "key",
                    {
                        "<BTN_CONF>": "[ Enter ]",
                        "<BTN_DASH>": "[ Esc ]",
                        "<BTN_L>": "[ G ]",
                        "<BTN_MENU>": "[ V ]",
                        "<BTN_R>": "[ H ]",
                        "<BTN_WARP>": "[ B ]",
                    },
                ),
                (
                    "common",
                    dict(),
                ),
            ]:
                for tag, value in layout.items():
                    line_part = line_part.replace(tag, value)

                if len(line_part) <= 54:
                    continue

                kind_by_problem[name] = line_part

            if "common" in kind_by_problem:
                if kind_by_problem["common"] == kind_by_problem["gamepad"]:
                    kind_by_problem.pop("gamepad")

                if kind_by_problem["common"] == kind_by_problem["key"]:
                    kind_by_problem.pop("key")

            for name, problem_line_part in kind_by_problem.items():
                print(
                    f"    [{name:7}] '{problem_line_part}' ({len(problem_line_part)}) from '{raw_line}'"
                )
