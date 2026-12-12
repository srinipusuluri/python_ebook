"""Lesson 7: Advanced Strings and Text Processing."""

import re

text = """
Contact: support@example.com
Phone: 555-123-4567
Date: 2026-12-12
"""

emails = re.findall(r"[\w.+-]+@[\w.-]+\.\w+", text)
phones = re.findall(r"\b\d{3}-\d{3}-\d{4}\b", text)
dates = re.findall(r"\b\d{4}-\d{2}-\d{2}\b", text)

cleaned = re.sub(r"\s+", " ", text).strip()

print(emails, phones, dates)
print(cleaned)
