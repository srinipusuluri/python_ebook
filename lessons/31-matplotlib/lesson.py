"""Lesson 31: Matplotlib."""

import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
revenue = [120, 135, 128, 160]

fig, ax = plt.subplots()
ax.plot(months, revenue, marker="o", label="Revenue")
ax.set_title("Monthly Revenue")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($K)")
ax.legend()
ax.grid(True)

fig.savefig("revenue_trend.png", dpi=150)
plt.show()
