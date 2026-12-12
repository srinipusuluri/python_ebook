"""Lesson 15: Lambda, map, filter, and reduce."""

from functools import reduce

employees = [
    {"name": "Asha", "salary": 150000},
    {"name": "Ben", "salary": 120000},
    {"name": "Carlos", "salary": 145000}
]

names = list(map(lambda e: e["name"], employees))
senior = list(filter(lambda e: e["salary"] >= 140000, employees))
total = reduce(lambda acc, e: acc + e["salary"], employees, 0)
ranked = sorted(employees, key=lambda e: e["salary"], reverse=True)

print(names, senior, total, ranked)
