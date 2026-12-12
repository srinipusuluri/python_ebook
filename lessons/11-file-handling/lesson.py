"""Lesson 11: File Handling."""

import json
import csv
from pathlib import Path

data = {
    "employee_id": 101,
    "name": "Asha",
    "skills": ["Python", "AI"]
}

Path("employee.json").write_text(
    json.dumps(data, indent=2),
    encoding="utf-8"
)

loaded = json.loads(
    Path("employee.json").read_text(encoding="utf-8")
)

with open("employees.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["id", "name"]
    )
    writer.writeheader()
    writer.writerow({"id": 101, "name": "Asha"})

print(loaded)
