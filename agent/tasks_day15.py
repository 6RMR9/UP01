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


class TopicAnalysis(BaseModel):
    topic: str = Field(description="Тема учебного вопроса")
    difficulty: str = Field(description="Уровень сложности")
    summary: str = Field(description="Краткий ответ")


class StudentInfo(BaseModel):
    name: str = Field(description="Имя студента")
    group: str = Field(description="Группа")
    score: int = Field(description="Балл")


class Ticket(BaseModel):
    category: str = Field(description="Категория обращения")
    priority: str = Field(description="Приоритет")
    summary: str = Field(description="Краткое описание")


def parse_text(text, model):
    request = Chat(
        messages=[
            Messages(
                role="system",
                content="Извлеки данные из текста строго по схеме. Не придумывай значения.",
            ),
            Messages(role="user", content=text),
        ],
        temperature=0.2,
        max_tokens=300,
    )

    with GigaChat(
        credentials=os.getenv("GIGACHAT_CREDENTIALS"),
        scope=os.getenv("GIGACHAT_SCOPE"),
        model="GigaChat-2",
        ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
        timeout=60,
    ) as client:
        response, parsed = client.chat_parse(
            request,
            response_format=model,
            strict=True,
        )
    return parsed


def main():
    samples = [
        ("вопрос", "Что такое список в Python?", TopicAnalysis),
        ("студент", "Студент Анна, группа 1ИИ-1, балл 85.", StudentInfo),
        ("обращение", "Не работает API, срочно нужна помощь.", Ticket),
    ]

    for name, text, model in samples:
        logging.info("Запрос: %s", name)
        try:
            parsed = parse_text(text, model)
            print("=== " + name + " ===")
            print(parsed)
            logging.info("Успешный ответ: %s", name)
        except Exception as error:
            print("Не удалось получить ответ:", name)
            logging.error("Ошибка запроса %s: %s", name, type(error).__name__)


if __name__ == "__main__":
    main()
