#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


from pathlib import Path

RU_DIR = Path(
    r"C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\Localize\en\msg"
)
ORIG_BASE = Path(
    r"C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\ChronoTrigger\out\Localize"
)
DE_DIR = ORIG_BASE / "de" / "msg"
JA_DIR = ORIG_BASE / "ja" / "msg"

# Маркеры служебных/пустых слотов в оригиналах и русском переводе
PLACEHOLDER_TOKENS: set[str] = {"Dummy", "Макет", "Заглушка", "ダミー"}

OK_LINE: dict[str, list[int]] = {
    "battle.txt": [26],
    "sfc_mon.txt": [248] + list(range(306, 332 + 1)),
    "monster.txt": list(range(306, 380 + 1)),
}


def read_lines(path: Path) -> list[str]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return [line.rstrip("\r\n") for line in f]


def is_keyed_file(lines: list[str]) -> bool:
    non_empty: list[str] = [ln for ln in lines if ln.strip()]
    if not non_empty:
        return False
    keyed: int = sum(1 for ln in non_empty if ln.startswith(("FLD_", "MSG_")))
    return (keyed / len(non_empty)) > 0.5


def slot_type(text: str) -> str:
    stripped: str = text.strip()
    if stripped == "":
        return "EMPTY"
    if stripped in ["???", "？？？", "? ? ? ? ? ?", "？？？？？？？"]:
        return "QQQ"
    if stripped in PLACEHOLDER_TOKENS:
        return "DUMMY"
    return "TEXT"


def compare_file(ru_file: Path, ref_file: Path, lang_label: str) -> list[str]:
    issues: list[str] = []
    if not ref_file.exists():
        return [f"  [{lang_label}] Файл отсутствует в оригинале"]

    ru_lines = read_lines(ru_file)
    ref_lines = read_lines(ref_file)

    if len(ru_lines) != len(ref_lines):
        issues.append(
            f"  [{lang_label}] Разное число строк: RU={len(ru_lines)} vs {lang_label}={len(ref_lines)}"
        )

    max_len = min(len(ru_lines), len(ref_lines))
    for idx in range(max_len):
        if (idx + 1) in OK_LINE.get(ru_file.name, []):
            continue

        ru_type: str = slot_type(ru_lines[idx])
        ref_type: str = slot_type(ref_lines[idx])
        if ru_type != ref_type:
            issues.append(
                f"  [{lang_label}] Строка {idx + 1}: RU={ru_type} ({ru_lines[idx]!r}) "
                f"!= {lang_label}={ref_type} ({ref_lines[idx]!r})"
            )

    return issues


def main() -> None:
    checked_count: int = 0
    problem_files: int = 0

    for ru_file in sorted(RU_DIR.glob("*.txt")):
        lines = read_lines(ru_file)
        if is_keyed_file(lines):
            continue

        checked_count += 1
        de_issues = compare_file(ru_file, DE_DIR / ru_file.name, "DE")
        ja_issues = compare_file(ru_file, JA_DIR / ru_file.name, "JA")

        if de_issues or ja_issues:
            problem_files += 1
            print(f"\n=== {ru_file.name} ===")

            for msg in de_issues[:15]:
                print(msg)
            if len(de_issues) > 15:
                print(f"  ... и ещё {len(de_issues) - 15} расхождений с DE")

            for msg in ja_issues[:15]:
                print(msg)
            if len(ja_issues) > 15:
                print(f"  ... и ещё {len(ja_issues) - 15} расхождений с JA")

    print(
        f"\nПроверка завершена. Бесключевых файлов проверено: {checked_count}, "
        f"с расхождениями: {problem_files}."
    )


if __name__ == "__main__":
    main()
