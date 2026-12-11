"""Задания 8, 11, 15, 20, 24, 28, 29 и 30 дня 17."""

from pathlib import Path

from normalize_corpus import normalize_text


def task08_compare():
    old_text = "Python   —  язык\n\nPython — язык"
    new_text = normalize_text(old_text)
    print("Задание 8. Было:", repr(old_text))
    print("Стало:", repr(new_text))


def task11_case_duplicates():
    text = "Python — язык\npython — язык\nPYTHON — язык"
    print("Задание 11. После нормализации:", repr(normalize_text(text)))


def task15_normalize_function():
    print("Задание 15. normalize_text() удаляет пробелы, дубли и служебные строки.")
    print(repr(normalize_text("  строка  \n---\nконец\nИсточник:")))


def task20_percent():
    before = 1000
    after = 800
    percent = (before - after) / before * 100
    print("Задание 20. Сокращение: {:.1f}%".format(percent))


def task24_summary():
    rows = []
    for path in sorted(Path("normalized").glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        rows.append((path.name, len(text), len(text.splitlines())))
    print("Задание 24. Сводка по корпусу:")
    for row in rows:
        print(row[0], "| символов:", row[1], "| строк:", row[2])


def task28_path_error():
    path = Path("cleaned/python_base.txt")
    print("Задание 28. Путь через Path:", path.name)
    try:
        Path(123)
    except TypeError as error:
        print("Ошибка при Path(число):", type(error).__name__)


def task29_clean_instruction():
    dirty = "  Для запуска используйте Python.  \n\n\nPython запускается командой python3.  "
    print("Задание 29. Очищенная инструкция:")
    print(normalize_text(dirty))


def task30_normalize_corpus():
    source = Path("cleaned")
    target = Path("normalized")
    before = 0
    after = 0
    for path in sorted(source.glob("*.txt")):
        old_text = path.read_text(encoding="utf-8")
        new_text = normalize_text(old_text)
        before = before + len(old_text)
        after = after + len(new_text)
    print("Задание 30. Символов до:", before, "после:", after)
    print("Файлов в normalized:", len(list(target.glob("*.txt"))))


if __name__ == "__main__":
    task08_compare()
    task11_case_duplicates()
    task15_normalize_function()
    task20_percent()
    task24_summary()
    task28_path_error()
    task29_clean_instruction()
    task30_normalize_corpus()
