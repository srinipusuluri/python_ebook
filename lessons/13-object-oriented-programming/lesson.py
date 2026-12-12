"""Lesson 13: Object-Oriented Programming."""

class Account:
    account_count = 0

    def __init__(self, name: str, revenue: float):
        self.name = name
        self._revenue = revenue
        Account.account_count += 1

    @property
    def revenue(self):
        return self._revenue

    @revenue.setter
    def revenue(self, value):
        if value < 0:
            raise ValueError("Revenue cannot be negative")
        self._revenue = value

    def summary(self):
        return f"{self.name}: ${self.revenue:,.2f}"

account = Account("ABC Corporation", 500000)
print(account.summary())
