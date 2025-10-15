# test_ollama.py
import requests
try:
    resp = requests.post(
        "http://localhost:11434/api/generate",
        json={"model":"llama2", "prompt":"Hello Ollama!", "stream": False},
        timeout=30
    )
    print("status:", resp.status_code)
    print("json:", resp.json())
except Exception as e:
    print("Error:", e)
