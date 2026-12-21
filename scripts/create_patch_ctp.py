import fnmatch
import zipfile
from pathlib import Path

DIR: Path = Path(__file__).parent.parent

TARGET_FOLDER: Path = DIR / "Localize"
if not TARGET_FOLDER.exists():
    raise FileNotFoundError(f"Directory '{TARGET_FOLDER}' not found.")

ARCHIVE_NAME: Path = DIR / "patch.ctp"

EXCLUDES: list[str] = []


def is_excluded(path: Path) -> bool:
    # Проверяем имя самого файла и всех родительских папок на совпадение с масками
    return any(
        fnmatch.fnmatch(part, pattern) for part in path.parts for pattern in EXCLUDES
    )


def main() -> None:
    print(f"Папка скрипта:   {DIR}")
    print(f"Архивация папки: {TARGET_FOLDER}")
    print(f"Итоговый архив:  {ARCHIVE_NAME}")
    print()

    with zipfile.ZipFile(ARCHIVE_NAME, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for file_path in TARGET_FOLDER.rglob("*"):
            if file_path.is_file():
                rel_path = file_path.relative_to(DIR)
                if not is_excluded(rel_path):
                    zf.write(file_path, arcname=rel_path)

    print("Архивация успешно завершена.")


if __name__ == "__main__":
    main()
