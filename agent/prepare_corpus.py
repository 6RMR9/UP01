from pathlib import Path


def clean_text(text):
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if line != "":
            lines.append(line)
    return "\n".join(lines)


def main():
    corpus = Path("corpus")
    cleaned = Path("cleaned")
    cleaned.mkdir(exist_ok=True)

    for path in sorted(corpus.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        result = clean_text(text)

        if result == "":
            print("Пустой документ:", path.name)
            continue

        (cleaned / path.name).write_text(result + "\n", encoding="utf-8")
        print(path.name, "символов до:", len(text), "после:", len(result))

    print("Очищенные документы сохранены в папку cleaned")


if __name__ == "__main__":
    main()
