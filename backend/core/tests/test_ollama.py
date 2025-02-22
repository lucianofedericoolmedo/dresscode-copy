from backend.core.services.ollama import OllamaApi


def test_ollama_api():
    ollama = OllamaApi()
    response = ollama.chat("Give me a short description of the sun")

    assert response.message.content is not None
