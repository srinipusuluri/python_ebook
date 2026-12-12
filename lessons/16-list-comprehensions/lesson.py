"""Lesson 16: List Comprehensions."""

records = [
    {"name": "Asha", "active": True, "score": 92},
    {"name": "Ben", "active": False, "score": 75},
    {"name": "Carlos", "active": True, "score": 84}
]

active_names = [r["name"] for r in records if r["active"]]
labels = [
    "Pass" if r["score"] >= 80 else "Review"
    for r in records
]
score_by_name = {r["name"]: r["score"] for r in records}
active_scores = (r["score"] for r in records if r["active"])

print(active_names, labels, score_by_name)
print(list(active_scores))
