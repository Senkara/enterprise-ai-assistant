import httpx

url = "http://127.0.0.1:8000/chat/stream"

data = {
    "message": "Explain Python in five paragraphs.",
    "model": "gpt-4o-mini",
    "provider": "openai",
    "conversation_id": None
}

with httpx.stream("POST", url, json=data, timeout=60) as response:

    print("Status:", response.status_code)

    print("Conversation ID:", response.headers.get("X-Conversation-ID"))

    for part in response.iter_text():
        print(part, end="", flush=True)