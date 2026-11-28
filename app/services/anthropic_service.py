import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()


def generate_anthropic_response(messages, model):
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    system_message = ""
    chat_messages = []

    for message in messages:
        if message["role"] == "system":
            system_message = message["content"]
        else:
            chat_messages.append(message)

    response = client.messages.create(
        model=model,
        system=system_message,
        messages=chat_messages,
        max_tokens=1024
    )

    return response.content[0].text
def stream_anthropic_response(messages, model):

    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    system_message = ""
    chat_messages = []

    for message in messages:
        if message["role"] == "system":
            system_message = message["content"]
        else:
            chat_messages.append(message)

    with client.messages.stream(
        model=model,
        system=system_message,
        messages=chat_messages,
        max_tokens=1024
    ) as stream:

        for text in stream.text_stream:
            yield text