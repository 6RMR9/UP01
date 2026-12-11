# День 15. Ошибки, логирование и Pydantic

## Что сделано

- Разобраны `try`, `except`, `finally`.
- Настроено логирование в `app.log`.
- Создана Pydantic-модель из четырёх полей.
- Получен структурированный ответ через `chat_parse()`.
- Проверены пустой ввод и ошибка API.
- Ключ API в лог не записывается.

## Файлы

| Файл | Назначение |
|---|---|
| `../agent/final_day15.py` | Итоговая программа дня |
| `../agent/tasks_day15.py` | Мини-программы 27–29 |
| `../agent/app.log` | Журнал событий |
| `../agent/prompts.py` | Системная инструкция |

## Запуск

```bash
cd ../agent
source ../.venv/bin/activate
python final_day15.py
```

## Pydantic-модель

```python
class AnswerResult(BaseModel):
    topic: str = Field(description="Тема вопроса")
    summary: str = Field(description="Краткий ответ")
    example: str = Field(description="Пример кода или команды")
    difficulty: str = Field(description="Уровень сложности")
```

## Результат

![Результат](screenshot.png)

Вход:

```text
Python: списки. Список хранит элементы. Пример: my_list = [1, 2]. Уровень: базовый.
```

Выход:

```text
Тема: Списки в Python
Краткий ответ: Список — это упорядоченная коллекция элементов.
Пример: my_list = [1, 2]
Уровень: базовый
```

## Пример try / except

```python
try:
    response = client.chat.create(request)
    answer = response.messages[0].content[0].text
except Exception as error:
    print("Ошибка запроса. Проверьте настройки и сеть.")
    logging.error("Ошибка запроса: %s", type(error).__name__)
```

## Пример логирования

```python
import logging

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)

logging.info("Программа запущена")
logging.warning("Пустой ввод")
logging.error("Ошибка запроса: %s", type(error).__name__)
```

## Фрагмент app.log

```text
2026-12-11 00:49:46,354 INFO Программа запущена
2026-12-11 00:49:49,900 INFO Отправка запроса в GigaChat
2026-12-11 00:49:52,176 INFO Успешный структурированный ответ
2026-12-11 02:51:35,971 WARNING Пустой ввод
```

Ключ API в журнал не записывается.

## Пример Pydantic-модели

```python
class AnswerResult(BaseModel):
    topic: str = Field(description="Тема вопроса")
    summary: str = Field(description="Краткий ответ")
    example: str = Field(description="Пример кода или команды")
    difficulty: str = Field(description="Уровень сложности")
```

## Пример объекта Pydantic

```python
result = AnswerResult(
    topic="Списки в Python",
    summary="Список — упорядоченная коллекция элементов.",
    example="my_list = [1, 2]",
    difficulty="базовый",
)
print(result.topic)
```

## Пример chat_parse()

```python
response, parsed = client.chat_parse(
    request,
    response_format=AnswerResult,
    strict=True,
)
print("Тема:", parsed.topic)
print("Краткий ответ:", parsed.summary)
```

## Обработанная ошибка

![Ошибка или пустой ввод](screenshot2.png)

При пустом вводе программа выводит сообщение и не отправляет запрос в API.

## Мини-программы 27–29

`tasks_day15.py` запускает три структурированных запроса:

```text
=== вопрос ===
topic='Список в Python' difficulty='Простой' summary='Список в Python — это изменяемый упорядоченный тип данных...'
=== студент ===
name='Анна' group='1ИИ-1' score=85
=== обращение ===
category='Проблема с работой' priority='Срочно' summary='Не работает API'
```

Все ошибки API записываются в `app.log`.

## Ответы на вопросы

1. `try` выполняет код, где может быть ошибка.
2. `except` перехватывает ошибку.
3. `Exception as error` сохраняет объект ошибки.
4. Техническая ошибка непонятна пользователю.
5. `401` — проблема с ключом или доступом.
6. `429` — слишком много запросов.
7. `500` — ошибка на стороне сервера.
8. Логирование — запись событий программы.
9. `app.log` нужен для диагностики.
10. `INFO` — обычное событие.
11. `WARNING` — предупреждение.
12. `ERROR` — ошибка.
13. Ключ нельзя писать в лог, потому что его могут прочитать.
14. `strip()` удаляет пробелы по краям.
15. Пустой ввод проверяют, чтобы не отправлять бессмысленный запрос.
16. Структурированный ответ — данные по заданным полям.
17. Его удобно обрабатывать программно.
18. Pydantic — библиотека проверки данных.
19. `BaseModel` — базовый класс модели.
20. `score: int` задаёт тип поля.
21. `Field` добавляет описание и правила.
22. `chat_parse()` получает структурированный ответ.
23. `response_format=Result` задаёт модель ответа.
24. `strict=True` требует строгого соответствия схеме.
25. В `parsed` находится объект Pydantic.
26. Поле получают через `parsed.topic`.
27. При ошибке structured output нужно обработать исключение и повторить запрос.

## Соответствие заданиям

| Задания | Где выполняется |
|---|---|
| 8, 11, 15, 19, 22 | `final_day15.py`: ошибка в лог, WARNING, `Field`, `strict=True`, пустой ввод |
| 26 | обработка ошибки `chat_parse()` в `final_day15.py` |
| 27, 28, 29 | `tasks_day15.py`: анализатор вопроса, извлечение студента, классификатор обращения |

## Вывод

Программа обрабатывает ошибки, пишет журнал и получает структурированный ответ.
