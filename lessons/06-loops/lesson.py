"""Lesson 6: Loops."""

employees = ["Asha", "Ben", "Carlos"]

for index, employee in enumerate(employees, start=1):
    print(index, employee)

targets = [100, 150, 200]
actuals = [110, 130, 225]

for target, actual in zip(targets, actuals):
    if actual < target:
        print("Below target:", actual)
    else:
        print("Target achieved:", actual)

count = 3
while count > 0:
    print("Attempts left:", count)
    count -= 1
