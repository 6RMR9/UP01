import logging
import os

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatCompletionRequest, ChatMessage, ChatModelOptions

from prompts import SYSTEM_PROMPT
from search import search

load_dotenv()

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)

messages = [
    ChatMessage(role="system", content=SYSTEM_PROMPT),
]
max_pairs = 3
exchange_count = 0

print("ИИ-помощник по Python, Git и Pandas")
print("Команды: история, очистить, выход")

with open("chat_history.txt", "a", encoding="utf-8") as log:
    log.write("\n=== Новый запуск ===\n")

logging.info("Запуск помощника")

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model="GigaChat-2",
    ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
    timeout=180,
) as client:
    while True:
        text = input("\nВы: ").strip()
        command = text.lower()

        if command == "выход" or command == "exit":
            print("До свидания.")
            break

        if text == "":
            print("Введите текст вопроса.")
            logging.warning("Пустой ввод")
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
            print("История очищена.")
            continue

        results = search(text)
        if not results:
            print("В базе знаний нет данных.")
            continue

        context_parts = []
        sources = []
        for result in results:
            context_parts.append(
                "[" + result["source"] + " чанк " + result["chunk_id"] + "] " + result["text"]
            )
            if result["source"] not in sources:
                sources.append(result["source"])

        context = "\n".join(context_parts)
        user_prompt = (
            "Вопрос: " + text + "\n"
            "Контекст:\n" + context + "\n"
            "Ответь по контексту. Если ответа нет, скажи об этом."
        )

        messages.append(ChatMessage(role="user", content=user_prompt))

        request = ChatCompletionRequest(
            messages=messages,
            model_options=ChatModelOptions(
                temperature=0.2,
                max_tokens=500,
            ),
        )

        print("Помощник думает...")
        logging.info("Запрос к GigaChat")

        try:
            response = client.chat.create(request)
            answer = response.messages[0].content[0].text
            print("Помощник:", answer)
            print("Источники:", sources)

            messages.append(ChatMessage(role="assistant", content=answer))
            exchange_count = exchange_count + 1

            with open("chat_history.txt", "a", encoding="utf-8") as log:
                log.write("Пользователь: " + text + "\n")
                log.write("Помощник: " + answer + "\n\n")

            if len(messages) > 1 + 2 * max_pairs:
                messages = [messages[0]] + messages[-2 * max_pairs:]

            print("Сообщений в истории:", len(messages))
            logging.info("Успешный ответ")
        except Exception as error:
            messages.pop()
            print("Ошибка запроса. Проверьте настройки и сеть.")
            logging.error("Ошибка запроса: %s", type(error).__name__)

print("Успешных обменов за запуск:", exchange_count)
