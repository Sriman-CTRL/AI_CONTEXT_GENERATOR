from dotenv import load_dotenv
load_dotenv()


def external_answer(question):
    try:
        import os
        import requests
        print("OPENROUTER KEY:", os.getenv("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"))

        api_key = os.getenv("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")

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "AI News Assistant"
        }

        payload = {
            "model": "meta-llama/llama-3-8b-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are providing factual background information to a news reader. "
                        "Be concise, neutral, and avoid speculation."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            "temperature": 0.2
        }

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        return data["choices"][0]["message"]["content"].strip()

    except Exception as e:
        print("OPENROUTER ERROR:", e)
        return "External background information could not be retrieved at this time."



def make_chunks(article_text):
    sentences = article_text.split(".")
    chunks = []

    for s in sentences:
        s = s.strip()
        if s != "":
            chunks.append(s)

    return chunks


def article_answer(article_text, question):
    chunks = make_chunks(article_text)
    q = question.lower()

    for c in chunks:
        c_lower = c.lower()

        if "when" in q and ("monday" in c_lower or "2023" in c_lower):
            return c

        if "where" in q and ("manipur" in c_lower or "delhi" in c_lower):
            return c

        # WHO questions – but NOT funding questions
    if "who" in q and "fund" not in q:
      if "security" in c_lower or "police" in c_lower:
        return c

  # IMPORTANT: return None if not found






def ask_news_ai(article_text, question):
    article_result = article_answer(article_text, question)

    if article_result is not None:
        return {
            "answer": article_result,
            "source": "From this article"
        }
    else:
        return {
            "answer": external_answer(question),
            "source": "External background"
        }



