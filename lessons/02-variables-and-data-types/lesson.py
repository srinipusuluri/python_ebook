"""Lesson 2: Variables and Data Types."""

employee_name = "Alex"
years_experience = 12
salary = 145000.50
is_architect = True

skills = ["Python", "Salesforce", "AI"]
profile = {
    "name": employee_name,
    "experience": years_experience,
    "skills": skills
}

print(type(salary))
print(profile["skills"])

raw_years = "15"
years = int(raw_years)
print(years + 1)
