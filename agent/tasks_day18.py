"""Задания 8, 11, 14, 18, 22, 25, 29, 30 и 31 дня 18."""

import csv
from pathlib import Path

from chunk_corpus import split_with_overlap


def task08_invalid_overlap():
    try:
        split_with_overlap("Текст", chunk_size=20, overlap=25)
    except ValueError as error:
        print("Задание 8. Ошибка отклонена:", error)


def task11_minimum_length():
    text = "Короткий текст для проверки минимальной длины фрагмента."
    chunks = split_with_overlap(text, chunk_size=20, overlap=5, minimum_length=20)
    print("Задание 11. Фрагментов длиной не меньше 20:", len(chunks))
    for chunk in chunks:
        print(len(chunk), repr(chunk))


def task14_length():
    chunks = split_with_overlap("Python " * 60, chunk_size=100, overlap=20)
    rows = [{"text": chunk, "length": len(chunk)} for chunk in chunks]
    print("Задание 14. Первый словарь:", {key: rows[0][key] for key in ("length",)})


def task18_three_chunks():
    text = "А" * 60 + "Б" * 60 + "В" * 60
    chunks = split_with_overlap(text, chunk_size=70, overlap=10)
    print("Задание 18. Три соседних чанка:")
    for chunk in chunks[:3]:
        print(len(chunk), chunk[:30], "...")


def task22_average():
    chunks = split_with_overlap("Python " * 120, chunk_size=120, overlap=30)
    average = sum(len(chunk) for chunk in chunks) / len(chunks)
    print("Задание 22. Средняя длина:", round(average, 1))


def task25_csv():
    chunks = split_with_overlap("Pandas " * 80, chunk_size=120, overlap=20)
    rows = []
    for number, chunk in enumerate(chunks, start=1):
        rows.append({"source": "demo.txt", "chunk_id": number, "length": len(chunk)})
    print("Задание 25. Строки для CSV:", rows[:3])


def task29_chunk_id():
    chunk_id = 2
    filename = "demo" + "_chunk_" + str(chunk_id) + ".txt"
    print("Задание 29. Имя файла:", filename)


def task30_two_sizes():
    text = Path("normalized/python_lang.txt").read_text(encoding="utf-8")
    small = split_with_overlap(text, chunk_size=200, overlap=30)
    large = split_with_overlap(text, chunk_size=400, overlap=60)
    print("Задание 30. chunk_size=200:", len(small), "chunk_size=400:", len(large))


def task31_corpus():
    rows = []
    for path in sorted(Path("normalized").glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for number, chunk in enumerate(split_with_overlap(text), start=1):
            rows.append({
                "source": path.name,
                "chunk_id": number,
                "length": len(chunk),
            })
    print("Задание 31. Документов:", len(list(Path("normalized").glob("*.txt"))))
    print("Всего чанков:", len(rows))


if __name__ == "__main__":
    task08_invalid_overlap()
    task11_minimum_length()
    task14_length()
    task18_three_chunks()
    task22_average()
    task25_csv()
    task29_chunk_id()
    task30_two_sizes()
    task31_corpus()
