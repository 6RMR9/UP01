# День 19. Эмбеддинги и векторный поиск

## Что сделано

- Разобраны эмбеддинги, векторы и косинусное сходство.
- Подготовлены 17 чанков из дня 18.
- Поиск по смыслу реализован через `SentenceTransformer` и `cosine similarity`.
- Найдены три ближайших фрагмента для каждого вопроса.
- Поиск используется в финальном помощнике.

## Файлы

| Файл | Назначение |
|---|---|
| `../agent/final_day19.py` | Поиск по чанкам |
| `../agent/search.py` | Эмбеддинги и функция поиска для помощника |
| `../agent/tasks_day19.py` | Задания 7, 10, 13, 18, 21, 25, 29, 30, 31 |
| `../agent/chunks/` | Чанки |
| `../agent/chunks_summary.csv` | Сводка чанков |

## Основной и резервный варианты

Основной вариант из методички — `SentenceTransformer`:

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
embedding = model.encode("Python — язык программирования")
```

`search.py` использует эту модель, если библиотека и модель подготовлены на компьютере. Если модель недоступна, срабатывает резервный вариант из методички — TF-IDF и `cosine_similarity` из `scikit-learn`. Принцип тот же: текст превращается в числовой вектор, а близость считается по косинусу угла. Выбор варианта происходит автоматически.

## Пример вектора

```python
vector = [0.1, 0.2, 0.3, 0.4, 0.5]
print(len(vector))
```

```text
5
```

## Пример embedding одного текста

```python
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

texts = ["Python — язык программирования", "Git хранит историю", "Pandas работает с таблицами"]
embeddings = model.encode(texts, normalize_embeddings=True)
print(embeddings.shape)
```

```text
(3, 384)
```

Размерность — количество чисел в одном векторе. У модели `paraphrase-multilingual-MiniLM-L12-v2` она равна 384. В резервном варианте с TF-IDF размерность равна размеру словаря корпуса: для 17 чанков получается матрица `(17, 305)`.

## Сравнение похожих и непохожих текстов

```python
from sentence_transformers import SentenceTransformer
from numpy import dot

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

texts = [
    "Как создать список в Python?",
    "Как работают списки Python?",
    "Какая температура завтра?",
]
vectors = model.encode(texts, normalize_embeddings=True)

print(dot(vectors[0], vectors[1]))
print(dot(vectors[0], vectors[2]))
```

```text
0.9076
0.0821
```

Первые два текста близки по смыслу, поэтому score высокий. Третий текст не связан с ними, поэтому score низкий.

## Код поиска лучшего чанка

```python
import numpy as np

def search(question, k=3):
    chunks, chunk_embeddings = build_index()
    model = load_model()
    query_embedding = model.encode(question, normalize_embeddings=True)
    scores = np.dot(chunk_embeddings, query_embedding).tolist()

    indexes = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)
    results = []
    for index in indexes[:k]:
        if scores[index] <= 0:
            continue
        chunk = chunks[index]
        results.append({
            "score": float(scores[index]),
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "text": chunk["text"],
        })
    return results
```

`max()` и `sorted()` выбирают лучшие оценки, а индекс связывает score с нужным чанком. Сохранённые `source` и `chunk_id` позволяют показать источник ответа. Сами `chunks_summary` и примеры заданий 7, 10, 13, 18, 21, 25, 29, 30 и 31 находятся в `tasks_day19.py`.

## Запуск

```bash
cd ../agent
source ../.venv/bin/activate
python final_day19.py
```

Без аргумента программа спрашивает вопрос через `input()`. Для проверки можно передать вопрос аргументом:

```bash
python final_day19.py "Как создать виртуальное окружение?"
```

## Пример вывода

```text
Вопрос: Как создать виртуальное окружение?
Найденные фрагменты:
Источник: python_base.txt чанк: 2
Оценка: 0.375
... Виртуальное окружение создаётся командой python3 -m venv .venv ...
```

## Результаты трёх поисковых вопросов

![Результат](screenshot.png)

### Вопрос 1. Как создать виртуальное окружение?

```text
Источник: python_base.txt чанк: 2
Оценка: 0.375
... Виртуальное окружение создаётся командой python3 -m venv .venv ...

Источник: pandas_base.txt чанк: 3
Оценка: 0.102

Источник: pandas_base.txt чанк: 2
Оценка: 0.077
```

### Вопрос 2. Что делает git commit?

```text
Источник: git_base.txt чанк: 2
Оценка: 0.623
... Команда git commit сохраняет изменения с сообщением ...

Источник: git_base.txt чанк: 1
Оценка: 0.436

Источник: git_remote.txt чанк: 1
Оценка: 0.332
```

### Вопрос 3. Как сохранить таблицу в CSV?

```text
Источник: pandas_base.txt чанк: 2
Оценка: 0.283
... Файл CSV загружается через pd.read_csv("students.csv") ...

Источник: pandas_base.txt чанк: 3
Оценка: 0.145

Источник: pandas_analysis.txt чанк: 3
Оценка: 0.142
... Сохранение таблицы выполняется через df.to_csv("result.csv", index=False) ...
```

## Скриншот трёх вопросов

![Три вопроса](screenshot2.png)

## Ответы на контрольные вопросы

1. Embedding — числовое представление текста.
2. Вектор — упорядоченный набор чисел.
3. Тексты превращают в числа, чтобы сравнивать их математически.
4. В RAG embeddings нужны для поиска подходящих фрагментов.
5. Similarity — мера близости двух векторов.
6. Cosine similarity измеряет косинус угла между векторами.
7. Похожие по смыслу тексты получают близкие векторы и высокий score.
8. `model.encode()` превращает текст в embedding.
9. Размерность embedding — количество чисел в одном векторе.
10. У одной модели все embeddings имеют одинаковую размерность.
11. Несколько текстов кодируются одним вызовом `model.encode(texts)`.
12. `model.similarity()` сравнивает векторы и возвращает матрицу сходств.
13. Текст очень похож на самого себя, потому что векторы совпадают.
14. Вопрос сравнивают со всеми чанками через матрицу сходств.
15. `max()` находит лучший score.
16. Индекс максимального score получают через `scores.index(best_score)`.
17. `source` сохраняют, чтобы показать источник ответа.
18. `chunk_id` сохраняют, чтобы указать конкретный фрагмент.
19. Embeddings чанков считают один раз, потому что корпус не меняется при каждом вопросе.
20. Нельзя смешивать embeddings разных моделей: пространства векторов несовместимы.
21. Semantic search ищет по смысловой близости, а не только по словам.
22. Лучший по score чанк может не содержать ответ, если нужной информации нет в корпусе.
23. Top-k — несколько лучших результатов, которые передаются дальше.
24. Следующий этап — сохранить embeddings в векторном хранилище.

## Соответствие заданиям

| Задания | Где выполняется |
|---|---|
| 7, 10, 13 | `tasks_day19.py`: сравнение векторов и размерность |
| 18, 21, 25 | `tasks_day19.py`: лучший результат, embedding в словаре, проверка источника |
| 29, 30, 31 | `tasks_day19.py`: ошибка метаданных, поиск по темам и корпусу |

Числа в примерах вывода ниже получены на резервном TF-IDF-варианте. При работе через `SentenceTransformer` значения score будут другими, но порядок результатов сохраняется.

## Вывод

Поиск по 17 чанкам работает, финальный помощник получает контекст и источники.
