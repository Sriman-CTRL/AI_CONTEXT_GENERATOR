import requests

API_KEY = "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"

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
