
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def generate_answer(question: str):

    payload = {
        "model": "llama3.2:3b",
        "prompt": question,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    return response.json()["response"]
