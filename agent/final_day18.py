import csv
from pathlib import Path

from chunk_corpus import split_with_overlap


def main():
    source = Path("normalized")
    target = Path("chunks")
    target.mkdir(exist_ok=True)

    rows = []
    chunk_id = 1

    for path in sorted(source.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        chunks = split_with_overlap(text)
        lengths = []

        for number, chunk in enumerate(chunks, start=1):
            name = path.stem + "_chunk_" + str(number) + ".txt"
            (target / name).write_text(chunk, encoding="utf-8")
            rows.append({
                "source": path.name,
                "chunk_id": chunk_id,
                "file": name,
                "length": len(chunk),
            })
            lengths.append(len(chunk))
            chunk_id = chunk_id + 1

        if lengths:
            average = sum(lengths) / len(lengths)
        else:
            average = 0
        print(path.name, "чанков:", len(chunks), "средняя длина:", round(average, 1))

    with open("chunks_summary.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["source", "chunk_id", "file", "length"])
        writer.writeheader()
        writer.writerows(rows)

    print("Всего чанков:", len(rows))


if __name__ == "__main__":
    main()
