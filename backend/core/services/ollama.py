from ollama import ChatResponse, Client


class OllamaApi:
    host = "http://ollama:11434/"
    model = "gemma2:2b"

    def __init__(self):
        self.client = Client(host=self.host)

    def chat(self, message, stream=False) -> ChatResponse:
        response: ChatResponse = self.client.chat(
            model=self.model,
            messages=[{"role": "user", "content": message}],
            stream=stream,
        )
        return response
