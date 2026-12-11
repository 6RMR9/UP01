# ИИ-помощник по Python, Git и Pandas

Учебный помощник для первой практики. Он отвечает на вопросы по Python, Git и Pandas, ищет контекст в локальном корпусе и показывает источники.

## Что используется

- Python 3.12;
- GigaChat-2, scope `GIGACHAT_API_PERS`;
- библиотека `gigachat`;
- `python-dotenv`;
- `pydantic`;
- `pandas`, `numpy`, `matplotlib`;
- `scikit-learn` для резервного TF-IDF-поиска;
- `sentence-transformers` для эмбеддингов (основной вариант дня 19);
- сертификат `certs/russian_trusted_root_ca_pem.crt`.

## Файлы

| Файл | Назначение |
|---|---|
| `main.py` | Финальный помощник: чат, история, RAG, логирование |
| `prompts.py` | SYSTEM_PROMPT |
| `search.py` | Поиск по чанкам |
| `main_before_day13.py` | Версия до дня 13 |
| `main_before_day14.py` | Версия дня 13 |
| `main_before_day19.py` | Версия дня 14 без RAG |
| `final_day15.py` | Pydantic и `chat_parse()` |
| `tasks_day15.py` | Мини-программы 27–29 |
| `prepare_corpus.py` | Подготовка корпуса |
| `normalize_corpus.py` | Очистка текста |
| `chunk_corpus.py` | Нарезка на чанки |
| `final_day19.py` | Проверка поиска |
| `tasks_day19.py` | Задания 7, 10, 13, 18, 21, 25, 29, 30, 31 |
| `requirements-embeddings.txt` | Зависимости для эмбеддингов (необязательно) |
| `corpus/` | Исходные документы |
| `cleaned/` | Очищенные документы |
| `normalized/` | Нормализованные документы |
| `chunks/` | Чанки для поиска |
| `chunks_summary.csv` | Сводка чанков |

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

В Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Перед запуском создайте `.env` по примеру `.env.example`.

## Команды помощника

- обычный вопрос — поиск в корпусе и ответ GigaChat;
- `история` — показать роли сообщений;
- `очистить` — оставить только system-сообщение;
- `выход` или `exit` — завершить работу.

## Как работает RAG

```text
вопрос → поиск по эмбеддингам (резерв — TF-IDF) по chunks → три фрагмента → контекст + вопрос → GigaChat-2 → ответ + источники
```

Корпус состоит из шести документов:

- `python_base.txt` — основы Python и виртуальное окружение;
- `python_lang.txt` — списки, словари, условия и циклы;
- `git_base.txt` — основы Git и коммиты;
- `git_remote.txt` — удалённый репозиторий, ветки и `.gitignore`;
- `pandas_base.txt` — Series, DataFrame и CSV;
- `pandas_analysis.txt` — фильтрация, сортировка и группировка.

Поиск выполняется в `search.py`. Используется `TfidfVectorizer` и `cosine_similarity` — резервный вариант из методички без тяжёлой модели эмбеддингов. Корпус нарезан на 17 чанков.

## Проверки

```bash
python final_day19.py
python final_day15.py
python main.py
```

Пример вопроса для поиска:

```text
Как создать виртуальное окружение?
```

Ожидаемый результат: найден фрагмент `python_base.txt` с командой `python3 -m venv .venv`.

## История и журнал

- В памяти хранится до трёх последних пар `user`/`assistant`.
- `chat_history.txt` хранит текст диалога.
- `app.log` хранит события и ошибки.
- Команда `очистить` не удаляет старый журнал.

## Безопасность

- ключ хранится только в `.env`;
- `.env` и `.venv` не входят в Git;
- сертификат публичный;
- в ответах не должно быть ключей и паролей;
- логи не содержат ключ API.

## Ограничения

- Если embedding-модель недоступна, резервный TF-IDF ищет по словам, а не по смыслу.
- История ограничена тремя парами.
- Ответы GigaChat нужно проверять по источникам.
- Для работы нужен интернет.
- Модель может ошибаться.
