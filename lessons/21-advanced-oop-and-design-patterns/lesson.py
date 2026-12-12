"""Lesson 21: Advanced OOP and Design Patterns."""

from typing import Protocol

class Retriever(Protocol):
    def search(self, query: str) -> list[str]:
        ...

class VectorRetriever:
    def search(self, query: str) -> list[str]:
        return [f"Vector result for {query}"]

class KeywordRetriever:
    def search(self, query: str) -> list[str]:
        return [f"Keyword result for {query}"]

class KnowledgeService:
    def __init__(self, retriever: Retriever):
        self.retriever = retriever

    def answer_context(self, query: str):
        return self.retriever.search(query)

service = KnowledgeService(VectorRetriever())
print(service.answer_context("refund policy"))
