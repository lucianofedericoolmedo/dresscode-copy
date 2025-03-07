import base64
from pathlib import Path

import pytest
from django.conf import settings

from backend.core.services.ollama import OllamaApi


@pytest.mark.skip
def test_ollama_api():
    ollama = OllamaApi(model=settings.MODEL_NAME)
    response = ollama.chat("Give me a short description of the sun")
    assert response.message.content is not None

    ollama = OllamaApi(model=settings.MODEL_NAME)
    response = ollama.generate("Give me a short description of the sun")
    assert response.response is not None

    ollama_vision = OllamaApi(model=settings.MODEL_NAME)
    response = ollama_vision.generate("Give me a short description of the sun")
    assert response.response is not None

    ollama_vision = OllamaApi(model=settings.MODEL_NAME)
    response = ollama_vision.chat("Give me a short description of the sun")
    assert response.message.content is not None


@pytest.mark.skip
def test_ollama_vision_api():
    ollama_vision = OllamaApi(model=settings.MODEL_NAME)

    image_path = Path(__file__).parent.parent.parent.parent / "test_jeans.jpg"

    with open(image_path, "rb") as img:
        encoded_string = base64.b64encode(img.read()).decode("utf-8")

    response = ollama_vision.generate("Describe this image.", image=encoded_string)

    assert response.response is not None
