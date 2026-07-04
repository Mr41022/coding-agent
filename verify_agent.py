import requests

payload = {
    "question": "What does the health endpoint do?",
    "files": [
        {
            "path": "app/main.py",
            "content": "def health():\n    return {'status': 'ok'}",
        }
    ],
    "repo_name": "demo/repo",
}

response = requests.post("http://127.0.0.1:8003/api/v1/agent", json=payload, timeout=20)
print(response.status_code)
print(response.text)
