"""Lesson 10: Exception Handling."""

class InsufficientFundsError(Exception):
    pass

def withdraw(balance: float, amount: float) -> float:
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise InsufficientFundsError("Insufficient balance")
    return balance - amount

try:
    balance = withdraw(1000, 1200)
except InsufficientFundsError as exc:
    print("Transaction rejected:", exc)
except ValueError as exc:
    print("Invalid input:", exc)
else:
    print("New balance:", balance)
finally:
    print("Transaction attempt completed")
