import logging
import os

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import Chat, Messages
from pydantic import BaseModel, Field

load_dotenv()

logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)


class AnswerResult(BaseModel):
    topic: str = Field(description="Тема вопроса")
    summary: str = Field(description="Краткий ответ")
    example: str = Field(description="Пример кода или команды")
    difficulty: str = Field(description="Уровень сложности")


def main():
    logging.info("Программа запущена")
    text = input("Введите учебный текст: ").strip()

    if text == "":
        logging.warning("Пустой ввод")
        print("Ошибка: пустой ввод.")
        return

    request = Chat(
        messages=[
            Messages(
                role="system",
                content=(
                    "Ты — учебный помощник по Python, Git и Pandas. "
                    "Извлеки из текста тему, краткий ответ, пример и уровень сложности. "
                    "Верни данные строго по схеме."
                ),
            ),
            Messages(role="user", content=text),
        ],
        temperature=0.2,
        max_tokens=400,
    )

    try:
        logging.info("Отправка запроса в GigaChat")
        with GigaChat(
            credentials=os.getenv("GIGACHAT_CREDENTIALS"),
            scope=os.getenv("GIGACHAT_SCOPE"),
            model="GigaChat-2",
            ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
            timeout=60,
        ) as client:
            response, parsed = client.chat_parse(
                request,
                response_format=AnswerResult,
                strict=True,
            )

        print("Тема:", parsed.topic)
        print("Краткий ответ:", parsed.summary)
        print("Пример:", parsed.example)
        print("Уровень:", parsed.difficulty)
        logging.info("Успешный структурированный ответ")
    except Exception as error:
        print("Ошибка запроса. Проверьте настройки и сеть.")
        logging.error("Ошибка запроса: %s", type(error).__name__)


if __name__ == "__main__":
    main()
