from fastapi import FastAPI
from pydantic import BaseModel
from rag import load_documents, retrieve
from openai import OpenAI
import os
from config import client

app = FastAPI()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

load_documents()

class ChatRequest(BaseModel):
    sessionId: str
    message: str

@app.post("/api/chat")
async def chat(req: ChatRequest):

    if not req.message:
        return {"error": "Message required"}

    retrieved = retrieve(req.message)

    if not retrieved:
        return {
            "reply": "I do not have enough information to answer that.",
            "retrievedChunks": 0
        }

    context = "\n\n".join([r[1] for r in retrieved])

    prompt = f"""
    You are a helpful assistant.
    Answer ONLY from the provided context.
    If not in context, say you don't know.

    Context:
    {context}

    Question:
    {req.message}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0.2,
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "reply": response.choices[0].message.content,
        "tokensUsed": response.usage.total_tokens,
        "retrievedChunks": len(retrieved)
    }