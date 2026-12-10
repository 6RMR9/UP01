from pathlib import Path


def normalize_text(text):
    lines = []
    seen = set()

    for line in text.splitlines():
        line = line.replace("\t", " ")
        line = line.replace("\u00a0", " ")
        line = " ".join(line.split())
        line = line.strip()

        if line == "":
            continue
        if line.lower() in {"---", "конец", "источник:"}:
            continue

        key = line.lower()
        if key in seen:
            continue

        seen.add(key)
        lines.append(line)

    return "\n".join(lines)


def main():
    source = Path("cleaned")
    target = Path("normalized")
    target.mkdir(exist_ok=True)

    for path in sorted(source.glob("*.txt")):
        old_text = path.read_text(encoding="utf-8")
        new_text = normalize_text(old_text)
        (target / path.name).write_text(new_text + "\n", encoding="utf-8")

        old_len = len(old_text)
        new_len = len(new_text)
        percent = 0
        if old_len > 0:
            percent = (old_len - new_len) / old_len * 100

        print(path.name)
        print("  было символов:", old_len)
        print("  стало символов:", new_len)
        print("  сокращение: {:.1f}%".format(percent))
        print("  строк: ", len(new_text.splitlines()))

    print("Нормализованные документы сохранены в папку normalized")


if __name__ == "__main__":
    main()
