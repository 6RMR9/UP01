# День 11. Подключение GigaChat

## Что сделано

- Проверены ключ, scope и сертификат.
- Создан `.env` с настройками.
- Установлены `gigachat` и `python-dotenv`.
- Выполнен первый запрос к GigaChat.
- Проверен список доступных моделей.

## Файлы

| Файл | Назначение |
|---|---|
| `../agent/day11_basic_request.py` | Первый запрос к GigaChat |
| `../agent/check_models.py` | Список моделей |
| `../agent/.env.example` | Пример настроек |
| `../agent/certs/russian_trusted_root_ca_pem.crt` | Сертификат |

## Запуск

```bash
cd ../agent
source ../.venv/bin/activate
python check_models.py
python day11_basic_request.py
```

В Windows PowerShell:

```powershell
cd ..\agent
..\.venv\Scripts\Activate.ps1
python check_models.py
python day11_basic_request.py
```

## Результат

![Результат](screenshot.png)

`check_models.py` выводит доступные модели, включая `GigaChat-2`.

На вопрос «Что такое Python?» GigaChat вернул ответ:

```text
Python — это высокоуровневый язык программирования общего назначения...
```

## Вывод

Подключение работает, сертификат принимается, ключ хранится только в `.env`.
