"""Lesson 4: Input, Output, and Strings."""

full_name = input("Full name: ").strip()
role = input("Role: ").strip().title()
salary = float(input("Annual salary: "))

first_name = full_name.split()[0]
print(f"{first_name} works as a {role}.")
print(f"Annual salary: ${salary:,.2f}")

text = "Python for AI Engineering"
print(text[0:6])
print(text.lower().replace("ai", "data"))
