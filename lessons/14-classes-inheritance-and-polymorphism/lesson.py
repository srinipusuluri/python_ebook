"""Lesson 14: Classes, Inheritance, and Polymorphism."""

from abc import ABC, abstractmethod

class Tool(ABC):
    @abstractmethod
    def execute(self, query: str) -> str:
        pass

class CustomerLookupTool(Tool):
    def execute(self, query: str) -> str:
        return f"Looking up customer: {query}"

class DocumentSearchTool(Tool):
    def execute(self, query: str) -> str:
        return f"Searching documents: {query}"

tools = [CustomerLookupTool(), DocumentSearchTool()]

for tool in tools:
    print(tool.execute("ABC Corporation"))
