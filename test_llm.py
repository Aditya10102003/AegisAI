import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3.1",
        "prompt": "What is a USB security risk?",
        "stream": False,
    },
    timeout=300,
)

print(response.json()["response"])