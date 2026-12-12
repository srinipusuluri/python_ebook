"""Lesson 8: Lists, Tuples, Sets, and Dictionaries."""

employees = [
    {"name": "Asha", "department": "AI", "salary": 150000},
    {"name": "Ben", "department": "CRM", "salary": 125000},
    {"name": "Carlos", "department": "AI", "salary": 145000}
]

ai_employees = [
    e for e in employees
    if e["department"] == "AI"
]

salary_by_name = {
    e["name"]: e["salary"]
    for e in employees
}

unique_departments = {
    e["department"] for e in employees
}

print(ai_employees)
print(salary_by_name)
print(unique_departments)
