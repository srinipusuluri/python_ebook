"""Lesson 35: RAG Applications."""

# Illustrative RAG flow using OpenAI and Chroma
from openai import OpenAI
import chromadb

client = OpenAI()
db = chromadb.PersistentClient(path="./chroma_db")
collection = db.get_or_create_collection("knowledge")

documents = [
    "Critical cases require immediate escalation.",
    "Billing disputes are reviewed by the finance team."
]

embeddings = client.embeddings.create(
    model="text-embedding-3-small",
    input=documents
).data

collection.add(
    ids=["doc-1", "doc-2"],
    documents=documents,
    embeddings=[item.embedding for item in embeddings]
)

question = "How are critical cases handled?"
query_vector = client.embeddings.create(
    model="text-embedding-3-small",
    input=[question]
).data[0].embedding

results = collection.query(
    query_embeddings=[query_vector],
    n_results=2
)

print(results["documents"])
