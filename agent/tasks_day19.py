"""Задания 7, 10, 13, 18, 21, 25, 29, 30 и 31 дня 19.

Основной вариант — эмбеддинги SentenceTransformer. Если модель не
подготовлена, используется резервный вариант с готовыми векторами.
"""

from search import MODEL_NAME, build_index, load_chunks, load_model, search


def cosine_similarity(a, b):
    a = list(a)
    b = list(b)
    length_a = sum(x * x for x in a) ** 0.5
    length_b = sum(x * x for x in b) ** 0.5
    return sum(x * y for x, y in zip(a, b)) / (length_a * length_b)


def embeddings_demo():
    texts = [
        "Как создать список в Python?",
        "Как работают списки Python?",
        "Какая температура завтра?",
    ]

    try:
        model = load_model()
        vectors = model.encode(texts, normalize_embeddings=True)
    except (ImportError, OSError, RuntimeError):
        print("Модель эмбеддингов недоступна — резервный вариант с готовыми векторами.")
        vectors = [
            [0.9, 0.1, 0.0],
            [0.85, 0.15, 0.0],
            [0.0, 0.0, 1.0],
        ]
    else:
        print("Модель:", MODEL_NAME)

    # Задание 10. Размерность embedding
    dimension = len(vectors[0])
    print("Размерность embedding:", dimension)
    print("Первые 5 чисел:", list(vectors[0])[:5])

    # Задание 7. Вектор сам с собой
    print("Сходство первого текста с самим собой:", round(cosine_similarity(vectors[0], vectors[0]), 4))

    # Задание 13. Сравнение похожего и непохожего текстов
    print("Похожие тексты:", round(cosine_similarity(vectors[0], vectors[1]), 4))
    print("Непохожие тексты:", round(cosine_similarity(vectors[0], vectors[2]), 4))


def search_demo():
    # Задание 21. В словари чанков добавляется embedding
    try:
        chunks, chunk_embeddings = build_index()
        print("Чанков в индексе:", len(chunks))
        print("Ключи первого чанка:", list(chunks[0].keys()))
        print("Размерность вектора чанка:", len(chunk_embeddings[0]))
    except (ImportError, OSError, RuntimeError):
        print("Embedding-модель недоступна: TF-IDF-поиск без векторов чанков.")
        chunks = load_chunks()
        print("Чанков в корпусе:", len(chunks))
        print("Ключи первого чанка:", list(chunks[0].keys()))
        print("Размерность embedding: недоступна без модели.")

    # Задания 18, 25, 29. Лучший чанк и метаданные
    for question in [
        "Как создать виртуальное окружение?",
        "Что делает git commit?",
        "Как сгруппировать данные в Pandas?",
    ]:
        print("\nВопрос:", question)
        results = search(question)
        if not results:
            print("Ничего не найдено.")
            continue
        best = results[0]
        print("Лучший источник:", best["source"], "чанк:", best["chunk_id"])
        print("Score:", round(best["score"], 3))
        print("Текст:", best["text"][:200])


if __name__ == "__main__":
    embeddings_demo()
    print()
    search_demo()
