#!/usr/bin/env python3
# -*- coding: utf-8 -*-

__author__ = "ipetrash"


from pathlib import Path

RU_ITEM = Path(
    r"C:\Users\ipetrash\PycharmProjects\ChronoTrigger-MaXVeeL-Fix\Localize\en\msg\item.txt"
)
ORIG_ITEM = Path(
    r"C:\Users\ipetrash\Downloads\CT_Explore v1.4.zip-29-1-4-1714538134\CT_Explore v1.4\ChronoTrigger\out\Localize\ja\msg\item.txt"
)

def main() -> None:
    raw_ru: bytes = RU_ITEM.read_bytes()
    encoding: str = "utf-8-sig" if raw_ru.startswith(b"\xef\xbb\xbf") else "utf-8"

    with RU_ITEM.open("r", encoding=encoding, newline="") as f:
        ru_lines: list[str] = f.read().splitlines(keepends=True)

    with ORIG_ITEM.open("r", encoding="utf-8-sig", newline="") as f:
        orig_lines: list[str] = f.read().splitlines(keepends=True)

    if len(ru_lines) != len(orig_lines):
        print(f"Внимание: разное число строк! RU={len(ru_lines)}, ORIG={len(orig_lines)}")
        return

    new_lines: list[str] = []
    changed: int = 0

    for idx, (ru_ln, orig_ln) in enumerate(zip(ru_lines, orig_lines), start=1):
        ru_clean = ru_ln.rstrip("\r\n")
        orig_clean = orig_ln.rstrip("\r\n")
        newline = ru_ln[len(ru_clean):]

        if orig_clean.strip() == "" and ru_clean.isdigit():
            new_lines.append(orig_clean + newline)
            changed += 1
            print(f"Строка {idx:>3}: {ru_clean!r} -> {orig_clean!r}")
        else:
            new_lines.append(ru_ln)

    with RU_ITEM.open("w", encoding=encoding, newline="") as f:
        f.write("".join(new_lines))

    print(f"\nГотово! Очищено строк в item.txt: {changed}.")

if __name__ == "__main__":
    main()
