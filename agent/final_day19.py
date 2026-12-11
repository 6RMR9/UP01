import sys

from search import search


def main():
    if len(sys.argv) > 1:
        question = sys.argv[1].strip()
        print("Вопрос:", question)
    else:
        question = input("Вопрос: ").strip()

    if question == "":
        print("Ошибка: пустой вопрос.")
        return

    results = search(question)

    if not results:
        print("В базе знаний нет данных.")
        return

    print("Найденные фрагменты:")
    for result in results:
        print("Источник:", result["source"], "чанк:", result["chunk_id"])
        print("Оценка:", round(result["score"], 3))
        print(result["text"][:250])
        print()


if __name__ == "__main__":
    main()
