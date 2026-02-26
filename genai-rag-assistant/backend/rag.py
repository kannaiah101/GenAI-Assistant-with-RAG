from embeddings import get_embedding
from vector_store import VectorStore
import json

vector_store = VectorStore()

def load_documents():
    with open("docs.json") as f:
        docs = json.load(f)

    for doc in docs:
        chunks = chunk_text(doc["content"])
        for chunk in chunks:
            emb = get_embedding(chunk)
            vector_store.add(emb, chunk)

def chunk_text(text, chunk_size=300):
    words = text.split()
    chunks = []
    for i in range(0, len(words), chunk_size):
        chunks.append(" ".join(words[i:i+chunk_size]))
    return chunks

def retrieve(query):
    query_emb = get_embedding(query)
    results = vector_store.search(query_emb)
    return results