"""Задания 9, 12, 15, 18, 21, 25, 26, 27 и 28 дня 16."""

from pathlib import Path

from prepare_corpus import clean_text


def task09_source_and_text():
    text = Path("corpus/python_base.txt").read_text(encoding="utf-8")
    document = {"source": "python_base.txt", "text": text}
    print("Задание 9. Ключи документа:", list(document.keys()))
    print("Источник:", document["source"], "символов:", len(document["text"]))


def task12_short_document():
    short = "Python — язык программирования."
    print("Задание 12. Длина короткого документа:", len(short), "символов")
    if len(short) < 100:
        print("Документ слишком короткий для корпуса.")


def task15_clean_text():
    dirty = "  Первая строка.  \n\n   Вторая строка.   \n"
    print("Задание 15. Было:", repr(dirty))
    print("После clean_text():", repr(clean_text(dirty)))


def task18_compare_before_after():
    path = Path("corpus/python_lang.txt")
    old_text = path.read_text(encoding="utf-8")
    new_text = clean_text(old_text)
    print("Задание 18. Символов до:", len(old_text), "после:", len(new_text))


def task21_longest_and_shortest():
    documents = []
    for path in sorted(Path("corpus").glob("*.txt")):
        documents.append((path.name, len(path.read_text(encoding="utf-8"))))
    documents.sort(key=lambda item: item[1])
    print("Задание 21. Самый короткий:", documents[0])
    print("Самый длинный:", documents[-1])


def task25_join_error():
    parts = ["первая", "вторая", "третья"]
    print("Задание 25. join со списком строк:", " ".join(parts))
    try:
        " ".join([1, 2, 3])
    except TypeError as error:
        print("Ошибка при join чисел:", type(error).__name__)


def task26_corpus_by_python():
    count = 0
    for path in sorted(Path("corpus").glob("*.txt")):
        if "python" in path.name:
            count = count + 1
    print("Задание 26. Документов по Python:", count)


def task27_own_topic():
    topics = {
        "python": 2,
        "git": 2,
        "pandas": 2,
    }
    print("Задание 27. Документы по темам:", topics)


def task28_corpus_table():
    rows = []
    for path in sorted(Path("corpus").glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        rows.append((path.name, len(text), len(text.split())))
    print("Задание 28. Таблица корпуса:")
    print("документ | символов | слов")
    for row in rows:
        print(row[0], "|", row[1], "|", row[2])


if __name__ == "__main__":
    task09_source_and_text()
    task12_short_document()
    task15_clean_text()
    task18_compare_before_after()
    task21_longest_and_shortest()
    task25_join_error()
    task26_corpus_by_python()
    task27_own_topic()
    task28_corpus_table()
