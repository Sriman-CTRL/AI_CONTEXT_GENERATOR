import requests

API_KEY = "      "

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "HTTP-Referer": "http://localhost",
    "X-Title": "AI News Assistant Test"
}

payload = {
    "model": "meta-llama/llama-3-8b-instruct",
    "messages": [
        {"role": "user", "content": "What does funding of militant attacks usually involve?"}
    ],
    "temperature": 0.2
}

resp = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers=headers,
    json=payload,
    timeout=30
)

print("Status:", resp.status_code)
print(resp.text)
