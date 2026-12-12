"""Lesson 34: LLM Integration with OpenAI."""

import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

response = client.responses.create(
    model="gpt-4.1-mini",
    instructions="You are a clear Python tutor.",
    input="Explain Python dictionaries with a short example."
)

print(response.output_text)

# Embeddings
embedding_response = client.embeddings.create(
    model="text-embedding-3-small",
    input=["Python is useful for AI engineering."]
)
vector = embedding_response.data[0].embedding
print("Embedding dimensions:", len(vector))
