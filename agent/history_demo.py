from gigachat.models import ChatMessage

from prompts import SYSTEM_PROMPT

messages = [
    ChatMessage(role="system", content=SYSTEM_PROMPT),
    ChatMessage(role="user", content="Вопрос 1"),
    ChatMessage(role="assistant", content="Ответ 1"),
    ChatMessage(role="user", content="Вопрос 2"),
    ChatMessage(role="assistant", content="Ответ 2"),
    ChatMessage(role="user", content="Вопрос 3"),
    ChatMessage(role="assistant", content="Ответ 3"),
    ChatMessage(role="user", content="Вопрос 4"),
    ChatMessage(role="assistant", content="Ответ 4"),
]

max_pairs = 3
print("До сокращения:", len(messages))
for message in messages:
    print(message.role)

if len(messages) > 1 + 2 * max_pairs:
    messages = [messages[0]] + messages[-2 * max_pairs:]

print("После сокращения:", len(messages))
for message in messages:
    print(message.role)
