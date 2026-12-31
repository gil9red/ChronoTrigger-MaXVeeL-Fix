#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

IGNORED_FILE_NAMES: list[str] = ["system.txt", "start.txt"]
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
    "FLD_MESI0_022",
    "FLD_MESI0_023",
    "FLD_KMES2_148",
    "FLD_KMES2_144",
    "FLD_KMES2_145",
    "FLD_KMES2_146",
    "FLD_KMES2_126",
    "FLD_KMES2_117",
    "FLD_KMES2_104",
    "FLD_KMES2_111",
    "FLD_KMES2_112",
    "FLD_KMES2_096",
    "FLD_KMES2_100",
    "FLD_KMES2_066",
    "FLD_KMES2_071",
    "FLD_KMES2_022",
    "FLD_KMES2_047",
    "FLD_KMES2_060",
    "FLD_KMES1_126",
    "FLD_KMES2_042",
    "FLD_KMES1_004",
    "FLD_KMES1_032",
    "FLD_KMES0_191",
    "FLD_KMES0_044",
    "FLD_KMES0_168",
    "FLD_EXMS2_219",
    "FLD_EXMS2_079",
    "FLD_EXMS2_087",
    "FLD_EXMS0_032",
    "FLD_COMU0_071",
    "FLD_COMU0_054",
    "FLD_COMU0_056",
    "FLD_COMU0_051",
    "FLD_COMU0_041",
    "FLD_COMU0_039",
    "FLD_COMU0_030",
    "FLD_COMU0_023",
    "FLD_COMU0_002",
    "FLD_COMU0_005",
    "FLD_COMU0_006",
    "FLD_COMU0_020",
    "FLD_CMES5_000",
    "FLD_CMES5_021",
    "FLD_CMES4_049",
    "FLD_CMES4_050",
    "FLD_CMES3_142",
    "FLD_CMES3_171",
    "FLD_CMES3_092",
    "FLD_CMES3_068",
    "FLD_CMES3_062",
    "FLD_CMES3_007",
    "FLD_CMES3_015",
    "FLD_KMES1_014",
    "FLD_MESI0_100",
    "FLD_MESK1_123",
    "FLD_MESK3_101",
    "FLD_MESS0_126",
    "FLD_EXMS2_019",
    "FLD_CMES1_038",
    "FLD_CMES2_089",
    "FLD_CMES2_222",
    "FLD_CMES1_108",
    "FLD_CMES1_109",
    "FLD_CMES0_228",
    "FLD_CMES0_229",
    "FLD_CMES0_224",
    "FLD_CMES0_145",
    "FLD_CMES0_174",
    "FLD_CMES0_076",
    "FLD_CMES0_137",
    "FLD_CMES0_144",
    "FLD_MESK2_039",
    "FLD_CMES3_182",
    "FLD_MESS0_039",
    # NOTE: Не используется в версии на ПК
    "FLD_CMES0_218",
    "FLD_COMU0_026",
    # TODO: Не проверить, непонятно где в игре можно посмотреть
    "MSG_EX_ITEMGET_ARMOR_026",
]

for localize_file in DIR_MSG.glob("*.txt"):
    if localize_file.name in IGNORED_FILE_NAMES:
        continue

    # print(f"Process {localize_file}")

    found_items: list[str] = []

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
                found_items.append(
                    f"    [{name:7}] '{problem_line_part}' ({len(problem_line_part)}) from '{raw_line}'"
                )

    if found_items:
        print(f"Found {localize_file}")

        for item in found_items:
            print(item)
