from ollama import ChatResponse, Client

from backend.core.services.ollama import OllamaApi


def test_ollama_library():
    client = Client(
        host="http://ollama:11434",
    )
    response: ChatResponse = client.chat(
        model="gemma2:2b",
        messages=[
            {
                "role": "user",
                "content": "Give me a short description of the sun",
            },
        ],
    )
    assert response.message.content is not None


def test_ollama_api():
    ollama = OllamaApi()
    response = ollama.chat("Give me a short description of the sun")

    assert response.message.content is not None
