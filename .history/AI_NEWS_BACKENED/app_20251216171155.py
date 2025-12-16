from fastapi import FastAPI
from pydantic import BaseModel
from logic import ask_news_ai

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    article: str
    question: str


@app.post("/ask")
def ask(req: AskRequest):
    result = ask_news_ai(req.article, req.question)
    return result
