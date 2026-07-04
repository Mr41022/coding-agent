import requests

payload = {
    "query": "health endpoint",
    "files": [
        {
            "path": "app/main.py",
            "content": "def health():\n    return {'status': 'ok'}",
        }
    ],
    "repo_name": "demo/repo",
}

response = requests.post("http://127.0.0.1:8004/api/v1/retrieve", json=payload, timeout=20)
print(response.status_code)
print(response.text)
