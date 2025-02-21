import requests

class OllamaApi:
    url = "http://ollama:11434/api/"
    model = "gemma2:2b"
    stream = False

    def plain_request(self, action: str, prompt: str) -> requests.Response:
        url = f"{self.url}{action}"
        response = requests.post(url, json={"model": self.model, "prompt": prompt, "stream": self.stream})

        return response
