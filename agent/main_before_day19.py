import os

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatCompletionRequest, ChatMessage, ChatModelOptions

from prompts import SYSTEM_PROMPT

load_dotenv()

messages = [
    ChatMessage(role="system", content=SYSTEM_PROMPT),
]
max_pairs = 3
exchange_count = 0

print("ИИ-помощник по Python, Git и Pandas")
print("Команды: история, очистить, выход")
print("Для выхода можно ввести ВЫХОД или выход.")

with open("chat_history.txt", "a", encoding="utf-8") as log:
    log.write("\n=== Новый запуск ===\n")

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model="GigaChat-2",
    ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
    timeout=60,
) as client:
    while True:
        text = input("\nВы: ").strip()
        command = text.lower()

        if command == "выход" or command == "exit":
            print("До свидания.")
            break

        if text == "":
            print("Введите текст вопроса.")
            continue

        if command == "история":
            print("Сообщений в истории:", len(messages))
            for message in messages:
                print(message.role)
            continue

        if command == "очистить":
            messages = [messages[0]]
            with open("chat_history.txt", "a", encoding="utf-8") as log:
                log.write("История текущего диалога очищена\n")
            print("История очищена. Правила помощника сохранены.")
            continue

        messages.append(ChatMessage(role="user", content=text))

        request = ChatCompletionRequest(
            messages=messages,
            model_options=ChatModelOptions(
                temperature=0.2,
                max_tokens=400,
            ),
        )

        print("Помощник думает...")

        try:
            response = client.chat.create(request)
            answer = response.messages[0].content[0].text
            print("Помощник:", answer)
            messages.append(ChatMessage(role="assistant", content=answer))
            exchange_count = exchange_count + 1

            with open("chat_history.txt", "a", encoding="utf-8") as log:
                log.write("Пользователь: " + text + "\n")
                log.write("Помощник: " + answer + "\n\n")

            if len(messages) > 1 + 2 * max_pairs:
                messages = [messages[0]] + messages[-2 * max_pairs:]

            print("Сообщений в истории:", len(messages))
        except Exception as error:
            print("Ошибка запроса. Проверьте настройки и сеть.")
            print("Тип ошибки:", type(error).__name__)

print("Успешных обменов за запуск:", exchange_count)
