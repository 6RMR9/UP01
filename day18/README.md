# День 18. RAG: чанки и перекрытие

## Что сделано

- Разобрано, зачем делить документы на чанки.
- Написана функция `split_with_overlap()`.
- Проверены размер чанка и перекрытие.
- Чанки сохранены в папку `chunks`.
- Создана сводка `chunks_summary.csv`.

## Файлы

| Файл | Назначение |
|---|---|
| `../agent/chunk_corpus.py` | Нарезка корпуса |
| `../agent/final_day18.py` | Итоговый запуск |
| `../agent/chunks/` | Текстовые чанки |
| `../agent/chunks_summary.csv` | Сводка |
| `../agent/tasks_day18.py` | Код заданий 8, 11, 14, 18, 22, 25, 29, 30, 31 |

## Простое разбиение строки

```python
text = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
chunk_size = 10
chunks = []
for start in range(0, len(text), chunk_size):
    chunks.append(text[start:start + chunk_size])
print(chunks)
```

```text
['ABCDEFGHIJ', 'KLMNOPQRST', 'UVWXYZ']
```

## Чанкинг с перекрытием

```python
def split_with_overlap(text, chunk_size, overlap):
    if overlap >= chunk_size:
        raise ValueError("overlap должен быть меньше chunk_size")
    step = chunk_size - overlap
    chunks = []
    for start in range(0, len(text), step):
        chunk = text[start:start + chunk_size].strip()
        if chunk != "":
            chunks.append(chunk)
    return chunks
```

При `chunk_size=20` и `overlap=5` шаг равен 15, поэтому соседние чанки перекрываются на пять символов.

## Проверка параметров

```python
if chunk_size <= 0:
    raise ValueError("chunk_size должен быть больше 0")
if overlap < 0:
    raise ValueError("overlap не может быть отрицательным")
if overlap >= chunk_size:
    raise ValueError("overlap должен быть меньше chunk_size")
```

## Словарь чанка

```python
{
    "source": "python_lang.txt",
    "chunk_id": 1,
    "text": "Список в Python создаётся квадратными скобками...",
    "length": 299,
}
```

## Три соседних чанка

```text
python_lang_chunk_1.txt:
Список в Python создаётся квадратными скобками: languages = ["Python", "Java"].
Элементы списка имеют индексы с нуля. Метод append() добавляет элемент в конец
списка, а len() возвращает количество элементов.

python_lang_chunk_2.txt:
: student = {"name": "Анна", "age": 18}. Значение получают по ключу: student["name"].
Новый ключ добавляется присваиванием. Условия записываются через if, elif и else.

python_lang_chunk_3.txt:
Цикл for перебирает элементы последовательности, а range() создаёт диапазон чисел.
Цикл while повторяется, пока условие истинно. Для выхода из цикла используется break.
```

В соседних чанках видно перекрытие: конец предыдущего фрагмента повторяется в начале следующего. Это ожидаемое поведение `overlap`.

## Папка chunks

```text
agent/chunks/
  git_base_chunk_1.txt
  git_base_chunk_2.txt
  git_remote_chunk_1.txt
  git_remote_chunk_2.txt
  git_remote_chunk_3.txt
  pandas_analysis_chunk_1.txt
  pandas_analysis_chunk_2.txt
  pandas_analysis_chunk_3.txt
  pandas_base_chunk_1.txt
  pandas_base_chunk_2.txt
  pandas_base_chunk_3.txt
  python_base_chunk_1.txt
  python_base_chunk_2.txt
  python_lang_chunk_1.txt
  python_lang_chunk_2.txt
  python_lang_chunk_3.txt
  python_lang_chunk_4.txt
```

## CSV-сводка

```text
source,chunk_id,length
git_base.txt,1,300
git_base.txt,2,158
git_remote.txt,1,300
git_remote.txt,2,300
git_remote.txt,3,215
pandas_analysis.txt,1,300
pandas_analysis.txt,2,300
pandas_analysis.txt,3,171
pandas_base.txt,1,300
pandas_base.txt,2,300
pandas_base.txt,3,175
python_base.txt,1,300
python_base.txt,2,300
python_lang.txt,1,299
python_lang.txt,2,300
python_lang.txt,3,300
python_lang.txt,4,135
```

## Запуск

```bash
cd ../agent
source ../.venv/bin/activate
python chunk_corpus.py
python final_day18.py
```

## Результат

![Результат](screenshot.png)

```text
git_base.txt чанков: 2 средняя длина: 229.0
git_remote.txt чанков: 3 средняя длина: 271.7
pandas_analysis.txt чанков: 3 средняя длина: 257.0
pandas_base.txt чанков: 3 средняя длина: 258.3
python_base.txt чанков: 2 средняя длина: 300.0
python_lang.txt чанков: 4 средняя длина: 258.5
Документов: 6
Всего чанков: 17
Средняя длина по корпусу: 261.9
```

Параметры: `chunk_size=300`, `overlap=50`, минимальная длина 100 символов.

## Скриншот трёх соседних чанков

![Три соседних чанка](screenshot2.png)

## Скриншот папки chunks

![Папка chunks](screenshot3.png)

## Ответы на вопросы

1. Чанк — фрагмент документа.
2. Чанки нужны, чтобы передавать модели только нужную часть.
3. `chunk_size` — размер чанка.
4. Маленький чанк теряет контекст.
5. Большой чанк содержит лишние данные.
6. `overlap` — перекрытие соседних чанков.
7. Перекрытие сохраняет смысл на границе.
8. `step = chunk_size - overlap`.
9. При `overlap >= chunk_size` шаг станет нулевым или отрицательным.
10. При `step = 0` цикл зациклится.
11. Срез строки: `text[start:start + chunk_size]`.
12. `range()` задаёт начало каждого чанка.
13. `strip()` убирает пробелы по краям.
14. Пустые чанки не нужны.
15. `minimum_length` отсеивает слишком короткие хвосты.
16. `source` — имя исходного документа.
17. `chunk_id` — номер чанка внутри документа.
18. `enumerate()` даёт номер при переборе.
19. Длина нужна для сводки.
20. `Path.stem` — имя файла без расширения.
21. Соседние чанки проверяют, чтобы не потерять смысл.
22. Размер в символах проще для учебного примера.
23. Следующий этап — эмбеддинги и поиск.

## Соответствие заданиям

| Задания | Где выполняется |
|---|---|
| 8, 11, 14 | проверки параметров, `minimum_length` и поле `length` |
| 18, 22 | визуальная проверка чанков и средняя длина |
| 25, 29, 30, 31 | CSV-сводка, имя файла, чанкинг одного документа и всего корпуса |

## Вывод

Корпус из шести документов нарезан на 17 чанков с перекрытием, сводка сохранена.
