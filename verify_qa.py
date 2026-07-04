import requests

payload = {
    "question": "What does the health endpoint do?",
    "files": [
        {
            "path": "app/main.py",
            "content": "def health():\n    return {'status': 'ok'}",
        }
    ],
}

response = requests.post("http://127.0.0.1:8001/api/v1/ask", json=payload, timeout=10)
print(response.status_code)
print(response.text)
