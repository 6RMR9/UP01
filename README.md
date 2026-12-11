# Учебная практика. Дни 1–19

Проект первой практики: **ИИ-помощник по Python, Git и Pandas**.

Практика состоит из 19 дней: от основ Python до RAG-помощника на GigaChat. Каждый день находится в отдельной папке `dayNN` и содержит README с пояснением. Начиная с дня 11 рабочий проект находится в папке `agent`.

## Структура

```text
day01/   Python: окружение, print, input, colorama
day02/   Типы данных, числа и строки
day03/   Условия if / elif / else
day04/   Списки и словари
day05/   Циклы и файлы
day06/   NumPy: основы
day07/   NumPy: двумерные массивы
day08/   Pandas: основы
day09/   Pandas: CSV, фильтрация, сортировка
day10/   Pandas groupby и Matplotlib
day11/   Подключение GigaChat
day12/   Первый помощник с SYSTEM_PROMPT
day13/   Промпт-шаблоны и настройки
day14/   Диалог с историей
day15/   Ошибки, логирование, Pydantic
day16/   RAG: корпус документов
day17/   RAG: очистка и нормализация
day18/   RAG: чанки и перекрытие
day19/   Эмбеддинги и поиск
agent/   Рабочий проект помощника
```

## Дни

| День | Тема | Итог |
|---|---|---|
| 1 | Python: окружение | `day01/README.md` |
| 2 | Типы данных и строки | `day02/README.md` |
| 3 | Условия | `day03/README.md` |
| 4 | Списки и словари | `day04/README.md` |
| 5 | Циклы и файлы | `day05/README.md` |
| 6 | NumPy: основы | `day06/README.md` |
| 7 | NumPy: 2D | `day07/README.md` |
| 8 | Pandas: основы | `day08/README.md` |
| 9 | Pandas: CSV | `day09/README.md` |
| 10 | groupby и графики | `day10/README.md` |
| 11 | GigaChat | `day11/README.md` |
| 12 | SYSTEM_PROMPT | `day12/README.md` |
| 13 | Промпт-шаблоны | `day13/README.md` |
| 14 | История диалога | `day14/README.md` |
| 15 | Ошибки и Pydantic | `day15/README.md` |
| 16 | Корпус RAG | `day16/README.md` |
| 17 | Нормализация | `day17/README.md` |
| 18 | Чанки | `day18/README.md` |
| 19 | Векторный поиск | `day19/README.md` |

## Запуск

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cd agent
python main.py
```

В Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
cd agent
python main.py
```

Для GigaChat нужен локальный `.env`:

```dotenv
GIGACHAT_CREDENTIALS=ваш_ключ
GIGACHAT_SCOPE=GIGACHAT_API_PERS
GIGACHAT_MODEL=GigaChat-2
GIGACHAT_CA_BUNDLE_FILE=certs/russian_trusted_root_ca_pem.crt
```

Файл `.env` не входит в Git. В репозитории есть только `.env.example`.

## Что умеет помощник

- отвечает на вопросы по Python, Git и Pandas;
- ищет три ближайших чанка в локальном корпусе из 17 фрагментов;
- передаёт контекст в GigaChat-2;
- показывает источники;
- ведёт историю диалога;
- понимает команды `история`, `очистить`, `выход`;
- пишет журнал в `chat_history.txt` и `app.log`.

## Проверки

- `python store.py` не нужен: поиск работает по чанкам в `agent/chunks`.
- `python final_day19.py` проверяет поиск по чанкам.
- `python final_day15.py` проверяет Pydantic и структурированный ответ.
- `python main.py` запускает финального помощника.

## Безопасность

- `.env` и ключ API не публикуются.
- Сертификат является публичным.
- `.venv`, `__pycache__`, логи и история не входят в Git.
- Нельзя отправлять модели пароли и персональные данные.

## Ограничения

- Поиск использует эмбеддинги `SentenceTransformer`; если модель недоступна — резервный TF-IDF.
- История ограничена тремя последними парами.
- Ответы модели нужно проверять по источникам.
- Для работы нужен интернет и действующий ключ GigaChat.
