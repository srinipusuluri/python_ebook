"""Lesson 36: LangChain and LangGraph."""

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

class SupportState(TypedDict):
    question: str
    category: str
    answer: str

def classify(state):
    q = state["question"].lower()
    category = "Billing" if "invoice" in q else "General"
    return {"category": category}

def answer(state):
    return {
        "answer": f"This is a {state['category']} request."
    }

builder = StateGraph(SupportState)
builder.add_node("classify", classify)
builder.add_node("answer", answer)
builder.add_edge(START, "classify")
builder.add_edge("classify", "answer")
builder.add_edge("answer", END)

graph = builder.compile()
print(graph.invoke({
    "question": "I need help with an invoice",
    "category": "",
    "answer": ""
}))
