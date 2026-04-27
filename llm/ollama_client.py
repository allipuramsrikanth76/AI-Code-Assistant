import requests
from config import OLLAMA_URL, MODEL_NAME


def generate_response(prompt):
    payload= {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload)

    if response.status_code == 200:
        return response.json()["response"]
    else:
        return f"Error: {response.text}"


