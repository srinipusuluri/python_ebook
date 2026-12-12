"""Lesson 30: Pandas."""

import pandas as pd

data = [
    {"account": "ABC", "industry": "Technology", "revenue": 500000},
    {"account": "XYZ", "industry": "Finance", "revenue": 300000},
    {"account": "MNO", "industry": "Technology", "revenue": 450000}
]

df = pd.DataFrame(data)

technology = df[df["industry"] == "Technology"]
summary = df.groupby("industry")["revenue"].agg(
    ["count", "sum", "mean"]
)

print(technology)
print(summary)
