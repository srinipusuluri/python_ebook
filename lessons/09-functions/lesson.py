"""Lesson 9: Functions."""

def calculate_payroll(
    base_salary: float,
    bonus_rate: float = 0.10,
    *allowances: float
) -> float:
    """Calculate annual compensation."""
    bonus = base_salary * bonus_rate
    return base_salary + bonus + sum(allowances)

def employee_profile(name: str, **details):
    return {"name": name, **details}

total = calculate_payroll(120000, 0.12, 3000, 2000)
profile = employee_profile(
    "Asha", role="Architect", location="Texas"
)

print(total)
print(profile)
