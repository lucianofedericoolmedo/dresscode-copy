import logging
import time

from ollama import ChatResponse, Client, GenerateResponse


class OllamaApi:
    host = "http://ollama:11434/"

    def __init__(self, model="gemma2:2b"):
        self.model = model
        self.client = Client(host=self.host)

    def chat(self, message, image=None, stream=False) -> ChatResponse:
        logging.info(f"Initiating chat with {self.model}")
        parameters = [
            {
                "role": "user",
                "content": message,
            }
        ]

        if image:
            parameters["images"] = [image]
        start_time = time.time()
        response: ChatResponse = self.client.chat(
            model=self.model,
            messages=parameters,
            stream=stream,
        )
        end_time = time.time()
        logging.info(f"Chat completed in {end_time - start_time:.2f} seconds")
        return response

    def generate(
        self, message, image: bytes | None = None, stream=False
    ) -> GenerateResponse:
        logging.info(f"Initiating generation by {self.model}")
        parameters = dict(
            model=self.model,
            prompt=message,
            stream=stream,
        )
        if image:
            parameters["images"] = [image]

        start_time = time.time()
        response: GenerateResponse = self.client.generate(**parameters)
        end_time = time.time()

        logging.info(f"Generation completed in {end_time - start_time:.2f} seconds")

        return response
