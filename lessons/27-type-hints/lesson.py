"""Lesson 27: Type Hints."""

from typing import TypedDict, Literal

class CaseRecord(TypedDict):
    case_id: str
    priority: Literal["Low", "Medium", "High"]
    summary: str

def summarize_case(case: CaseRecord) -> str:
    return f"{case['priority']}: {case['summary']}"

case: CaseRecord = {
    "case_id": "5001",
    "priority": "High",
    "summary": "Customer cannot access billing"
}

print(summarize_case(case))
