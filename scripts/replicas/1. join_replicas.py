#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from common import update_replicas

DEBUT_MSG_ID: str = "FLD_MESK0_058"

TEXT: str = r"""
#S1-S3,12345678901234567890\<S1>1\<S2>2\<S3>3
#S4-S6,12345678901234567890\<S4>4\<S5>5\<S6>6
#S7-S9,12345678901234567890\<S7>7\<S8>8\<S9>9
#S10-S12,12345678901234567890\<S10>10\<S11>11\<S12>12
#S13-S15,12345678901234567890\<S13>13\<S14>14\<S15>15


    [common ] 'невыносимый пророк. Отныне Зиал будет Королевством Далтона!' (59) from 'FLD_CMES3_118,Далтон: Безумная старуха исчезла, а с ней и этот\невыносимый пророк. Отныне Зиал будет Королевством Далтона!'
    [common ] 'позволили мне убедить Королеву, что я оракул немалой силы.' (58) from 'FLD_CMES3_142,<NAME_MAG>: Я жил лишь мыслью\о том, чтобы убить Лавоса.<PAGE>\С тех пор, как его разрыв во времени запер\меня в Средних Веках...<PAGE>\И когда я уже вызвал его в свой замок,\вы явились, чтобы помешать.<PAGE>\И вот я снова прохожу через портал,\только чтобы оказаться в этой эпохе...<PAGE>\Ирония, не так ли?<PAGE>\Будучи из будущего, мои знания о прошлом\позволили мне убедить Королеву, что я оракул немалой силы.\И снова я пытался вызвать чудовище.<PAGE>\Но никакие книги по истории не могли подготовить\меня к тому, что произошло...<PAGE>\Невозможно представить силу Лавоса!\Перед ним все — как листья, развеваемые\горькими ветрами под чёрными крыльями Смерти.<PAGE>\Продолжайте в том же духе, и ваша участь\будет такой же, как у этого дурака <NAME_CRO>!'
    [common ] 'что прибивает к берегу, так что если подождать, у него,' (55) from 'FLD_CMES3_171,Заглядывайте сюда время от времени. Он продаёт всё,\что прибивает к берегу, так что если подождать, у него,\скорее всего, появятся новые товары.'
Found C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\Localize\en\msg\comu0.txt

FLD_CMES2_018,<NAME_AYL>: Зовут <NAME_AYL>.\<NAME_AYL> нравятся сильные мужчины.\Поэтому <NAME_AYL> нравится <NICK_CRO>!
FLD_CMES2_027,<NAME_AYL>: Ро-бот? Что это?\<NAME_AYL> не знает.
FLD_CMES2_095,<NAME_AYL>: Буха-а... !
FLD_CMES2_097,<NAME_AYL>: <NICK_CRO> ещё может пить?\<NAME_AYL> больше не может...
FLD_CMES2_121,<NAME_AYL>: Хр-р-р... Хр-р-р! *храп*


"""

replicas: dict[str, str] = {}
replicas_with_hash: dict[tuple[str, int], str] = dict()
for line in TEXT.splitlines():
    line = line.strip()
    if not line or line.startswith(("#", "Found")):
        continue

    # Формат строки из check_exceeding_46_lines.py
    if m := re.search(r" from '(.+?)'$", line):
        line = m.group(1)

    msg_id, msg = line.split(",", maxsplit=1)
    replicas[msg_id] = msg
    replicas_with_hash[(msg_id, hash(msg))] = msg

items: list[str] = [
    rf"<PAGE>\{seq}/{len(replicas_with_hash)}. {msg_id}<PAGE>\{msg}"
    for seq, ((msg_id, _), msg) in enumerate(replicas_with_hash.items(), 1)
]

text: str = "".join(items)
text = text.removeprefix("<PAGE>\\")

print(text)

# NOTE: Сразу обновить оригинальные файлы - полезно, если редактировать тут же
print()
print(f"Обновление файлов с репликами: {', '.join(sorted(replicas.keys()))}")
update_replicas(replicas=replicas)

if DEBUT_MSG_ID and text:
    print()
    print(f"Заполнение отладочной реплики {DEBUT_MSG_ID}")

    replicas: dict[str, str] = {
        DEBUT_MSG_ID: text,
    }
    update_replicas(replicas=replicas)
