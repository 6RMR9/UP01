import os

from dotenv import load_dotenv
from gigachat import GigaChat
from gigachat.models import ChatCompletionRequest, ChatMessage

from prompts import SYSTEM_PROMPT

load_dotenv()

question = input("Вопрос: ").strip()

request = ChatCompletionRequest(
    messages=[
        ChatMessage(role="system", content=SYSTEM_PROMPT),
        ChatMessage(role="user", content=question),
    ]
)

print("Отправляем запрос...")

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model=os.getenv("GIGACHAT_MODEL", "GigaChat-2"),
    ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
    timeout=60,
) as client:
    response = client.chat.create(request)

print("Ответ:")
print(response.messages[0].content[0].text)
