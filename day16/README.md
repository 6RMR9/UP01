# День 16. RAG: корпус документов

## Что сделано

- Создана папка `corpus`.
- Подготовлены шесть документов по трём темам: Python, Git и Pandas.
- Изучены источник, метаданные и структура корпуса.
- Написан `prepare_corpus.py`.
- Очищенные копии сохранены в `cleaned`.

## Файлы

| Файл | Назначение |
|---|---|
| `../agent/corpus/python_base.txt` | Основы Python и окружение |
| `../agent/corpus/python_lang.txt` | Списки, словари, условия, циклы |
| `../agent/corpus/git_base.txt` | Основы Git и коммиты |
| `../agent/corpus/git_remote.txt` | Удалённый репозиторий, ветки, `.gitignore` |
| `../agent/corpus/pandas_base.txt` | Series, DataFrame и CSV |
| `../agent/corpus/pandas_analysis.txt` | Фильтрация, сортировка, groupby |
| `../agent/prepare_corpus.py` | Подготовка корпуса |
| `../agent/final_day16.py` | Итоговая программа дня |
| `../agent/tasks_day16.py` | Код заданий 9, 12, 15, 18, 21, 25, 26, 27, 28 |
| `../agent/cleaned/` | Очищенные документы |

## Структура папки corpus

```text
agent/corpus/
  git_base.txt
  git_remote.txt
  pandas_analysis.txt
  pandas_base.txt
  python_base.txt
  python_lang.txt
```

## Код поиска файлов

```python
from pathlib import Path

corpus = Path("corpus")
for path in sorted(corpus.glob("*.txt")):
    print(path.name)
```

`glob("*.txt")` находит все текстовые файлы, а `sorted()` задаёт постоянный порядок.

## Код чтения всех документов

```python
documents = []
for path in sorted(corpus.glob("*.txt")):
    text = path.read_text(encoding="utf-8")
    documents.append({"source": path.name, "text": text})

print("Документов:", len(documents))
```

Словарь `source + text` хранит имя источника вместе с текстом. Это пригодится при поиске и выводе ссылок.

## Функция clean_text()

```python
def clean_text(text):
    lines = []
    for line in text.splitlines():
        line = line.strip()
        if line != "":
            lines.append(line)
    return "\n".join(lines)
```

`splitlines()` делит текст на строки, `strip()` убирает пробелы по краям, `join()` собирает строки обратно.

## Проверка пустого документа

```python
result = clean_text(text)
if result == "":
    print("Пустой документ:", path.name)
    continue
```

Пустой документ не даёт пользы для поиска, поэтому его нужно обнаружить и пропустить.

## Структура папки cleaned

```text
agent/cleaned/
  git_base.txt
  git_remote.txt
  pandas_analysis.txt
  pandas_base.txt
  python_base.txt
  python_lang.txt
```

## Запуск

```bash
cd ../agent
source ../.venv/bin/activate
python prepare_corpus.py
python final_day16.py
```

## Результат

![Результат](screenshot.png)

```text
git_base.txt слов: 56 символов: 408
git_remote.txt слов: 95 символов: 715
pandas_analysis.txt слов: 70 символов: 671
pandas_base.txt слов: 89 символов: 675
python_base.txt слов: 66 символов: 567
python_lang.txt слов: 117 символов: 885
Всего документов: 6
```

## Скриншот папок

![Папки corpus и cleaned](screenshot2.png)

## Ответы на вопросы

1. RAG — дополнение ответа найденными документами.
2. Внешние документы дают актуальные факты.
3. Корпус — набор документов по теме.
4. Документ — один текстовый файл.
5. Источник — имя файла, откуда взят фрагмент.
6. Метаданные — сведения о документе.
7. Имя источника нужно для ссылки в ответе.
8. Корпус должен соответствовать одной задаче.
9. Качество документов важнее количества.
10. `Path` удобно работает с путями.
11. `glob()` ищет файлы по шаблону.
12. `*.txt` означает все текстовые файлы.
13. `read_text()` читает файл.
14. `encoding="utf-8"` нужен для русского текста.
15. Словарь хранит текст и источник вместе.
16. `strip()` удаляет пробелы по краям.
17. `splitlines()` делит текст на строки.
18. `join()` собирает строки обратно.
19. Пустой документ не даёт пользы.
20. Длину проверяют, чтобы отсеять слишком короткие файлы.
21. `mkdir(exist_ok=True)` создаёт папку без ошибки.
22. `write_text()` записывает текст.
23. Очищенная копия нужна для следующего этапа.
24. Следующий этап — нормализация текста.

## Соответствие заданиям

| Задания | Где выполняется |
|---|---|
| 9, 12, 15, 18, 21 | `tasks_day16.py` |
| 25, 26, 27, 28 | `tasks_day16.py` |

## Вывод

Корпус из шести документов подготовлен и очищен, у каждого документа сохранено имя источника.
