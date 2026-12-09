"""Точка входа консольного приложения «Библиотека»."""
from pathlib import Path
import sys

# Поддержка запуска как изнутри library/, так и из родительской папки
APP_DIR = Path(__file__).resolve().parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from cli import run_cli
from exceptions import LibraryError
from services import Library
from storage import JsonStorage


def main() -> None:
    if len(sys.argv) > 2:
        print("Использование: python main.py [путь_к_файлу.json]")
        return

    default_path = APP_DIR / "library_data.json"
    storage_path = Path(sys.argv[1]) if len(sys.argv) == 2 else default_path

    try:
        storage = JsonStorage(storage_path)
        library = Library(storage)
    except LibraryError as error:
        print(f"Не удалось загрузить библиотеку: {error}")
        return

    run_cli(library)


if __name__ == "__main__":
    main()
