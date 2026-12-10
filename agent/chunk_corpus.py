import csv
from pathlib import Path


def split_with_overlap(text, chunk_size=500, overlap=100):
    if chunk_size <= 0:
        raise ValueError("chunk_size должен быть больше нуля")
    if overlap < 0:
        raise ValueError("overlap не может быть отрицательным")
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")

    step = chunk_size - overlap
    chunks = []

    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size].strip()
        if chunk == "":
            continue
        if len(chunk) < 100 and start > 0:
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
    chunk_id = 1

    for path in sorted(source.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        chunks = split_with_overlap(text)

        for number, chunk in enumerate(chunks, start=1):
            name = path.stem + "_chunk_" + str(number) + ".txt"
            (target / name).write_text(chunk, encoding="utf-8")
            rows.append({
                "source": path.name,
                "chunk_id": chunk_id,
                "file": name,
                "length": len(chunk),
            })
            chunk_id = chunk_id + 1

        print(path.name, "чанков:", len(chunks))

    with open("chunks_summary.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["source", "chunk_id", "file", "length"])
        writer.writeheader()
        writer.writerows(rows)

    print("Всего чанков:", len(rows))
    print("Сводка сохранена в chunks_summary.csv")


if __name__ == "__main__":
    main()
