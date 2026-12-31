#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


import io
import json
import time

from pathlib import Path

import ollama

from PIL import Image
from pydantic import BaseModel, Field

from crop_with_two_displays import PATH_DIR_CROPPED


class DialogueExtraction(BaseModel):
    has_dialogue: bool = Field(
        description="True, если на скриншоте открыто диалоговое окно с текстом; False, если диалогового окна нет"
    )
    raw_text: str = Field(
        default="",
        description="Весь текст из диалогового окна построчно. Каждая визуальная строка на экране ОБЯЗАТЕЛЬНО должна быть отделена символом переноса \\n. Не склеивай строки в один абзац!",
    )


OLLAMA_URL: str = "192.168.0.173:11434"
OLLAMA_MODEL: str = "qwen3.5:9b"


client = ollama.Client(host=OLLAMA_URL)


PROMPT: str = """
Ты OCR-парсер скриншотов из игры Chrono Trigger.
Найди тёмную рамку диалогового окна (в верхней или нижней части экрана).

Если диалогового окна НЕТ — верни has_dialogue: false и raw_text: "".

Если диалоговое окно ЕСТЬ — верни has_dialogue: true и перепиши текст из рамки в raw_text по следующим строгим правилам:
1. КАЖДАЯ визуальная строчка текста на скриншоте должна заканчиваться переносом строки (\\n).
2. КАТЕГОРИЧЕСКИ ЗАПРЕЩЕНО склеивать соседние строки в одну длинную строку! Сколько строк нарисовано в рамке на экране (1, 2, 3 или 4), ровно столько строк через \\n должно быть в raw_text.
3. Переписывай текст символ в символ, сохраняя имена (например, "Лукка:"), пробелы, дефисы и знаки препинания.
4. Игнорируй весь текст за пределами тёмной рамки диалога.
""".strip()


DIR: Path = Path(__file__).parent
PATH_DIALOGUES: Path = DIR / "dialogues.json"


def preprocess_image(image_path: Path, max_width: int = 1280) -> bytes:
    with Image.open(image_path) as img:
        if img.width > max_width:
            ratio = max_width / img.width
            new_size = (max_width, int(img.height * ratio))
            img = img.resize(new_size, Image.Resampling.LANCZOS)

        buf = io.BytesIO()
        img.convert("RGB").save(buf, format="JPEG", quality=90)
        return buf.getvalue()


def extract_dialogue_from_screenshot(
    image_path: str | Path,
    model: str = OLLAMA_MODEL,
) -> DialogueExtraction:
    img_data: bytes = preprocess_image(Path(image_path))

    response = client.generate(
        model=model,
        prompt=PROMPT,
        images=[img_data],
        format=DialogueExtraction.model_json_schema(),
        think=False,
        options={
            "temperature": 0,
            "num_ctx": 4096,
            "repeat_penalty": 1.1,
        },
    )

    tps: float = response.eval_count / (response.eval_duration / 1e9)
    print(
        f"AI Statistics:\n"
        f"Generation speed: {tps:.2f} tokens/sec\n"
        f"Total time: {response.total_duration / 1e9:.2f} sec\n"
        f"Tokens (Prompt/Completion): {response.prompt_eval_count} / {response.eval_count}\n"
    )

    rs_text: str | None = response.response or response.thinking
    print(f"Response text: {rs_text}")
    assert rs_text

    return DialogueExtraction.model_validate_json(rs_text)


def main() -> None:
    file_by_extracted: dict[str, str] = dict()

    for img_path in PATH_DIR_CROPPED.rglob("*.*"):
        if img_path.suffix.lower() not in [".png", ".jpg", ".jpeg"]:
            continue

        print(f"File: {img_path}")

        result: DialogueExtraction = extract_dialogue_from_screenshot(img_path)
        print(result)

        if not result.has_dialogue:
            continue

        file_by_extracted[img_path.name] = result.raw_text
        img_path.unlink()

        print()
        time.sleep(1)

    PATH_DIALOGUES.write_text(
        json.dumps(file_by_extracted, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
