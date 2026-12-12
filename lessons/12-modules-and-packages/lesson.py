"""Lesson 12: Modules and Packages."""

# math_utils.py
def calculate_growth(previous, current):
    if previous == 0:
        raise ValueError("Previous value cannot be zero")
    return (current - previous) / previous * 100

# main.py
from math_utils import calculate_growth

if __name__ == "__main__":
    print(calculate_growth(100, 115))
