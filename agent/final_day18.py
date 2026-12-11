import csv
from pathlib import Path

from chunk_corpus import split_with_overlap


def main():
    source = Path("normalized")
    target = Path("chunks")
    target.mkdir(exist_ok=True)

    rows = []
    documents = 0
    total_length = 0

    for path in sorted(source.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        chunks = split_with_overlap(text, minimum_length=100)
        lengths = []

        for number, chunk in enumerate(chunks, start=1):
            name = path.stem + "_chunk_" + str(number) + ".txt"
            (target / name).write_text(chunk, encoding="utf-8")
            rows.append({
                "source": path.name,
                "chunk_id": number,
                "length": len(chunk),
            })
            lengths.append(len(chunk))
            total_length = total_length + len(chunk)

        if lengths:
            average = sum(lengths) / len(lengths)
        else:
            average = 0
        documents = documents + 1
        print(path.name, "чанков:", len(chunks), "средняя длина:", round(average, 1))

    with open("chunks_summary.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["source", "chunk_id", "length"])
        writer.writeheader()
        writer.writerows(rows)

    total_average = 0
    if rows:
        total_average = total_length / len(rows)

    print("Документов:", documents)
    print("Всего чанков:", len(rows))
    print("Средняя длина по корпусу:", round(total_average, 1))


if __name__ == "__main__":
    main()
