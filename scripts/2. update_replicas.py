#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from pathlib import Path

TEXT: str = r"""


1/8. FLD_CMES3_118<PAGE>\Далтон: Безумная старуха исчезла, а с ней и этот\невыносимый пророк. Отныне Зиал будет Королевством\Далтона!<PAGE>\2/8. FLD_CMES3_142<PAGE>\<NAME_MAG>: Я жил лишь мыслью о том, чтобы убить Лавоса.<PAGE>\С тех пор, как его разрыв во времени запер меня в Средних\Веках...<PAGE>\И когда я уже вызвал его в свой замок, вы явились, чтобы\помешать.<PAGE>\И вот я снова прохожу через портал, только чтобы оказаться\в этой эпохе...<PAGE>\Ирония, не так ли?<PAGE>\Будучи из будущего, мои знания о прошлом позволили мне\убедить Королеву, что я оракул немалой силы.\И снова я пытался вызвать чудовище.<PAGE>\Но никакие книги по истории не могли подготовить меня к\тому, что произошло...<PAGE>\Невозможно представить силу Лавоса!\Перед ним все — как листья, развеваемые горькими ветрами\под чёрными крыльями Смерти.<PAGE>\Продолжайте в том же духе, и ваша участь будет такой же,\как у этого дурака <NAME_CRO>!<PAGE>\3/8. FLD_CMES3_171<PAGE>\Заглядывайте сюда время от времени. Он продаёт всё, что\прибивает к берегу, так что если подождать, у него, скорее\всего, появятся новые товары.<PAGE>\4/8. FLD_CMES2_018<PAGE>\<NAME_AYL>: Зовут <NAME_AYL>.\<NAME_AYL> нравятся сильные мужчины.\Поэтому <NAME_AYL> нравится <NICK_CRO>!<PAGE>\5/8. FLD_CMES2_027<PAGE>\<NAME_AYL>: Ро-бот? Что это?\<NAME_AYL> не знает.<PAGE>\6/8. FLD_CMES2_095<PAGE>\<NAME_AYL>: Буха-а... !<PAGE>\7/8. FLD_CMES2_097<PAGE>\<NAME_AYL>: <NICK_CRO> ещё может пить?\<NAME_AYL> больше не может...<PAGE>\8/8. FLD_CMES2_121<PAGE>\<NAME_AYL>: Хр-р-р... Хр-р-р! *храп*


"""

DIR: Path = Path(__file__).parent.parent
DIR_MSG: Path = DIR / "Localize" / "en" / "msg"
if not DIR_MSG.exists():
    raise FileNotFoundError(f"Directory '{DIR_MSG}' not found.")

replicas: dict[str, str] = dict()
for replica in re.split(r"\d+/\d+\. ", TEXT):
    replica = replica.strip()
    if not replica:
        continue

    replica = replica.removesuffix("<PAGE>\\")

    msg_id, msg = replica.split("<PAGE>\\", maxsplit=1)
    replicas[msg_id] = msg
    print(f"{msg_id},{msg}")

print()

FILE_CHARSET: str = "utf-8"


def _escape_line(text: str) -> str:
    return text.replace("\\", "\\\\")


for localize_file in DIR_MSG.glob("*.txt"):
    print(f"Process {localize_file}")

    text: str = localize_file.read_text(FILE_CHARSET)

    new_text: str = text
    for msg_id, msg in replicas.items():
        new_text = re.sub(
            f"{_escape_line(msg_id)},.+",
            f"{_escape_line(msg_id)},{_escape_line(msg)}",
            new_text,
        )

    if text != new_text:
        print("    Modified!")

        with open(localize_file, "w", encoding=FILE_CHARSET) as f:
            f.write(new_text)
