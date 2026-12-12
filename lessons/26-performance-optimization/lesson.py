"""Lesson 26: Performance Optimization."""

# Replace repeated nested scans with a dictionary index
accounts = [
    {"id": "A1", "name": "ABC"},
    {"id": "A2", "name": "XYZ"}
]
contacts = [
    {"account_id": "A2", "name": "Mia"},
    {"account_id": "A1", "name": "Noah"}
]

account_by_id = {a["id"]: a for a in accounts}

for contact in contacts:
    account = account_by_id.get(contact["account_id"])
    print(contact["name"], account["name"] if account else None)
