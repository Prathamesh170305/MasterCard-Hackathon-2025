# app.py
import os
import requests
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

# Load API key from .env
load_dotenv()
GROQ_API_KEY = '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' # ensure you have GROQ_API_KEY in .env

app = FastAPI(title="RAG + Groq LLM API")

origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # or ["*"] for all origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QuestionRequest(BaseModel):
    question: str

# Dummy retriever function for RAG
# Replace this with your real document retrieval logic
def retrieve(query: str):
    return [
        "RAG combines retrieval and generation for better answers.",
        "It uses a document retrieval system to find relevant info.",
        "LLMs generate text using retrieved context to improve accuracy."
    ]

# Function to call Groq LLM
def ask_groq_llm(question: str, context_chunks: list):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    # Combine context and user question
    context_text = "\n".join(context_chunks)
    prompt = f"Use the following context to answer the question:\n{context_text}\n\nQuestion: {question}"

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        return answer
    except Exception as e:
        return f"Error contacting Groq API: {str(e)}"

# Helper to format raw answer into structured JSON
def format_rag_answer(raw_text: str):
    # Split into paragraphs and remove empty lines
    lines = [line.strip() for line in raw_text.split("\n") if line.strip()]
    return {"paragraphs": lines}

@app.post("/api/ask")
async def ask_question(request: QuestionRequest):
    question = request.question
    context_chunks = retrieve(question)        # RAG retrieval step
    raw_answer = ask_groq_llm(question, context_chunks)
    structured_answer = format_rag_answer(raw_answer)
    return {"answer": structured_answer}
