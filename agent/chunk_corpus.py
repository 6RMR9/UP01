import csv
from pathlib import Path


def split_with_overlap(text, chunk_size=300, overlap=50, minimum_length=100):
    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше нуля")
    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")
    if minimum_length < 0:
        raise ValueError("minimum_length не может быть отрицательным")

    step = chunk_size - overlap
    chunks = []

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size].strip()
        if chunk == "":
            continue
        if len(chunk) < minimum_length and start > 0:
            continue
        chunks.append(chunk)
        if start + chunk_size >= len(text):
            break

    return chunks


def main():
    source = Path("normalized")
    target = Path("chunks")
    target.mkdir(exist_ok=True)

    rows = []
    total_length = 0

    for path in sorted(source.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        chunks = split_with_overlap(text)

        for chunk_id, chunk in enumerate(chunks, start=1):
            name = path.stem + "_chunk_" + str(chunk_id) + ".txt"
            (target / name).write_text(chunk, encoding="utf-8")
            rows.append({
                "source": path.name,
                "chunk_id": chunk_id,
                "length": len(chunk),
            })
            total_length = total_length + len(chunk)

        print(path.name, "чанков:", len(chunks))

    with open("chunks_summary.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["source", "chunk_id", "length"])
        writer.writeheader()
        writer.writerows(rows)

    average = 0
    if rows:
        average = total_length / len(rows)

    print("Документов:", len(list(source.glob("*.txt"))))
    print("Всего чанков:", len(rows))
    print("Средняя длина по корпусу:", round(average, 1))
    print("Сводка сохранена в chunks_summary.csv")


if __name__ == "__main__":
    main()
