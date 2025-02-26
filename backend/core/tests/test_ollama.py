from pathlib import Path

from backend.core.services.ollama import OllamaApi


def test_ollama_api():
    ollama = OllamaApi()
    response = ollama.generate("Give me a short description of the sun")
    assert response.response is not None

    ollama_vision = OllamaApi(model="moondream")
    response = ollama_vision.generate("Give me a short description of the sun")
    assert response.response is not None

    ollama = OllamaApi()
    response = ollama.chat("Give me a short description of the sun")
    assert response.message.content is not None

    ollama_vision = OllamaApi(model="moondream")
    response = ollama_vision.chat("Give me a short description of the sun")
    assert response.message.content is not None


def test_ollama_vision_api():
    ollama_vision = OllamaApi(model="moondream-fashion")

    image_path = Path(__file__).parent.parent.parent.parent / "test.jpg"

    with open(image_path, "rb") as img:
        response = ollama_vision.generate("Describe this image.", image=img)

    assert response.response is not None
