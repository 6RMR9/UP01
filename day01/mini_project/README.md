# Мини-проект дня 1

Отдельная папка с собственным виртуальным окружением. Задание 14 дня 1.

## Создание окружения

```bash
cd mini_project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install colorama
python -m pip freeze > requirements.txt
```

PowerShell:

```powershell
cd mini_project
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install colorama
python -m pip freeze > requirements.txt
```

## Запуск

```bash
python main.py
```

Скриншот активации окружения и запуска прикладывается к отчёту дня 1.
