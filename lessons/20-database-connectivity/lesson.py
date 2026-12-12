"""Lesson 20: Database Connectivity."""

import sqlite3

connection = sqlite3.connect("crm.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    revenue REAL
)
""")

cursor.execute(
    "INSERT INTO accounts(name, revenue) VALUES (?, ?)",
    ("ABC Corporation", 500000)
)

connection.commit()

cursor.execute(
    "SELECT name, revenue FROM accounts WHERE revenue > ?",
    (100000,)
)

for row in cursor.fetchall():
    print(row)

connection.close()
