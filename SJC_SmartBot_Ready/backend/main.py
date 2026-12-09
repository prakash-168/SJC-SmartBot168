from pathlib import Path
from typing import Literal
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from chatbot import answer_question

ROOT = Path(__file__).resolve().parent.parent

app = FastAPI(title="SJC SmartBot API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    question: str
    language: Literal["en", "ta"] = "en"

@app.get("/")
def home():
    return {"message": "SJC SmartBot API is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat")
def chat(data: ChatRequest):
    result = answer_question(data.question, data.language)
    return result
