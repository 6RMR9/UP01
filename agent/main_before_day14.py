import os

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatCompletionRequest, ChatMessage, ChatModelOptions

from prompts import SYSTEM_PROMPT

# Чтение настроек подключения из .env
load_dotenv()

# Ввод исходных данных пользователя
data = input("Что вы уже знаете по теме: ").strip()
limit = input("Ограничение (можно пропустить): ").strip()
goal = input("Какой результат нужен: ").strip()
format_choice = input("Формат ответа (1 — краткий, 2 — пошаговый): ").strip()

if limit == "":
    limit = "не указано"

if data == "" or goal == "":
    print("Ошибка: обязательные поля не заполнены.")
elif format_choice != "1" and format_choice != "2":
    print("Ошибка: выберите формат 1 или 2.")
else:
    if format_choice == "1":
        format_text = "краткий ответ"
    else:
        format_text = "пошаговый ответ"

    # Сборка пользовательского промпта через f-строку
    user_prompt = f"""Исходные данные: {data}
Ограничение: {limit}
Желаемый результат: {goal}
Формат ответа: {format_text}"""

    print("Сформированный запрос:")
    print(user_prompt)

    # Системная инструкция и пользовательский запрос
    request = ChatCompletionRequest(
        messages=[
            ChatMessage(role="system", content=SYSTEM_PROMPT),
            ChatMessage(role="user", content=user_prompt),
        ],
        model_options=ChatModelOptions(
            temperature=0.2,
            max_tokens=400,
        ),
    )

    print("Отправляем запрос...")

    with GigaChat(
        credentials=os.getenv("GIGACHAT_CREDENTIALS"),
        scope=os.getenv("GIGACHAT_SCOPE"),
        model="GigaChat-2",
        ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
        timeout=60,
    ) as client:
        response = client.chat.create(request)

    # Извлечение текста ответа
    answer = response.messages[0].content[0].text

    print("Ответ:")
    print(answer)

    # Сохранение последнего успешного запроса и ответа
    with open("last_prompt.txt", "w", encoding="utf-8") as file:
        file.write(user_prompt)

    with open("last_answer.txt", "w", encoding="utf-8") as file:
        file.write(answer)

    print("Файлы last_prompt.txt и last_answer.txt обновлены.")
