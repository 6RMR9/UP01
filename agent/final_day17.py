from pathlib import Path

from normalize_corpus import normalize_text


def main():
    source = Path("cleaned")
    target = Path("normalized")
    target.mkdir(exist_ok=True)

    total_before = 0
    total_after = 0

    for path in sorted(source.glob("*.txt")):
        old_text = path.read_text(encoding="utf-8")
        new_text = normalize_text(old_text)
        (target / path.name).write_text(new_text + "\n", encoding="utf-8")
        total_before = total_before + len(old_text)
        total_after = total_after + len(new_text)
        print(path.name, len(old_text), "->", len(new_text))

    print("Всего символов до:", total_before)
    print("Всего символов после:", total_after)


if __name__ == "__main__":
    main()
