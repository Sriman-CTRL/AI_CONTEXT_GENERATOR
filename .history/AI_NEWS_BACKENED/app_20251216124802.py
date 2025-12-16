from fastapi import FastAPI
from pydantic import BaseModel
from logic import ask_news_ai

app = FastAPI()

class AskRequest(BaseModel):
    article: str
    question: str


@app.post("/ask")
def ask(req: AskRequest):
    result = ask_news_ai(req.article, req.question)
    return result
