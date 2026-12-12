"""Lesson 24: Testing with pytest."""

# test_calculator.py
import pytest

def calculate_growth(previous, current):
    if previous <= 0:
        raise ValueError("Previous value must be positive")
    return (current - previous) / previous * 100

@pytest.mark.parametrize(
    "previous,current,expected",
    [(100, 110, 10), (200, 250, 25)]
)
def test_growth(previous, current, expected):
    assert calculate_growth(previous, current) == expected

def test_invalid_previous():
    with pytest.raises(ValueError):
        calculate_growth(0, 100)
