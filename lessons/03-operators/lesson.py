"""Lesson 3: Operators."""

revenue = 500_000
growth_rate = 0.15
projected = revenue * (1 + growth_rate)

salary = 140_000
eligible = salary >= 120_000 and growth_rate > 0.10

skills = ["Python", "AI", "Salesforce"]
has_python = "Python" in skills

print(projected, eligible, has_python)
