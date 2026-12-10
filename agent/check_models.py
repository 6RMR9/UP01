import os

from dotenv import load_dotenv
from gigachat import GigaChat

load_dotenv()

with GigaChat(
    credentials=os.getenv("GIGACHAT_CREDENTIALS"),
    scope=os.getenv("GIGACHAT_SCOPE"),
    model=os.getenv("GIGACHAT_MODEL", "GigaChat-2"),
    ca_bundle_file=os.getenv("GIGACHAT_CA_BUNDLE_FILE"),
    timeout=60,
) as client:
    for model in client.get_models().data:
        print(model.id_)
