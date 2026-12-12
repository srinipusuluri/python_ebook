"""Lesson 5: Conditional Statements."""

experience = 12
certifications = 5
role = "Architect"

if experience >= 10 and certifications >= 3:
    eligibility = "Senior track"
elif experience >= 5:
    eligibility = "Intermediate track"
else:
    eligibility = "Foundation track"

print(eligibility)

status = "Approved" if role == "Architect" else "Review"
print(status)
