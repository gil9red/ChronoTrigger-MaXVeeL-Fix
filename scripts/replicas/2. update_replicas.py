#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import re
from common import update_replicas


TEXT: str = r"""


1/8. FLD_KMES0_165<PAGE>\Вы вышли из моего шкафа, да?\Что вы здесь делаете?<PAGE>\2/8. FLD_KMES0_199<PAGE>\Великий Повелитель Тьмы даровал нам Лавоса давно своей\могучей магией.<PAGE>\3/8. FLD_MSG01_074<PAGE>\Старейшина: С Радужной Раковиной мы смогли бы создать\призматические доспехи против магии.<PAGE>\Но я сомневаюсь, правильно ли доверился тому молодому\человеку. Он называет себя великим исследователем, но\можно ли ему верить?<PAGE>\4/8. FLD_MSG01_185<PAGE>\Тома: Я выследил Радужную Раковину, которую меня нанял\найти старейшина Дорино. Она, кажется, на маленьком\острове.<PAGE>\Но вот загвоздка.\Я не знаю, на каком!<PAGE>\Деньги, которые он мне дал, тоже закончились.\О, что же делать?<PAGE>\5/8. FLD_MSG01_176<PAGE>\Не могу поверить, что легендарный Герой — мальчик из\нашей деревни!<PAGE>\6/8. FLD_CMES0_187<PAGE>\Гонцы говорят, армия Повелителя Тьмы достигла моста\Зенан. Что теперь будет, интересно.<PAGE>\7/8. FLD_CMES2_093<PAGE>\<NAME_AYL>: Сейчас праздник, так что пьём!\<NICK_CRO> и <NAME_AYL> соревнуются, кто больше выпьет!<PAGE>\8/8. FLD_CMES1_089<PAGE>\Кстати, <NAME_ROB>, что ты хочешь делать после того, как я\закончу ремонт?


"""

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

update_replicas(replicas)
