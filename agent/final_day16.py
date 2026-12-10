from pathlib import Path

from prepare_corpus import clean_text


def main():
    corpus = Path("corpus")
    cleaned = Path("cleaned")
    cleaned.mkdir(exist_ok=True)

    total = 0
    for path in sorted(corpus.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        result = clean_text(text)
        words = len(result.split())

        if result == "":
            print("Пустой документ:", path.name)
            continue
        if len(result) < 100:
            print("Слишком короткий документ:", path.name)

        (cleaned / path.name).write_text(result + "\n", encoding="utf-8")
        total = total + 1
        print(path.name, "слов:", words, "символов:", len(result))

    print("Всего документов:", total)


if __name__ == "__main__":
    main()
