from config import OPENROUTER_API_KEY
import requests



def external_answer(question):
    try:
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json",
            "HTTP-Referer": "http://localhost",
            "X-Title": "AI News Assistant"
        }

        payload = {
            "model": "meta-llama/llama-3-8b-instruct",
            "messages": [
                {
                    "role": "system",
                    "content": "Provide factual background information. Be neutral and concise."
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
        return response.json()["choices"][0]["message"]["content"].strip()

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


def ask_news_ai(article, question):

    article_answer = find_answer_in_article(article, question)

    if article_answer:
        return {
            "answer": article_answer,
            "source": "From this article"
        }

    return {
        "answer": external_answer(question),
        "source": "External background"
    }




STOP_WORDS = {
    "what", "is", "the", "a", "an", "of", "to", "with",
    "who", "when", "where", "why", "how"
}

def extract_keywords(question):
    words = question.lower().replace("?", "").split()
    return [w for w in words if w not in STOP_WORDS]


def find_answer_in_article(article, question):
    keywords = extract_keywords(question)
    sentences = article.split(".")

    for s in sentences:
        match_count = 0
        for k in keywords:
            if k in s.lower():
                match_count += 1

        if match_count >= 2:   # threshold
            return s.strip()

    return None




