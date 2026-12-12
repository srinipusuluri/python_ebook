"""Lesson 29: NumPy."""

import numpy as np

rng = np.random.default_rng(42)

prices = np.array([300000, 400000, 500000])
areas = np.array([1500, 1800, 2200])

price_per_sqft = prices / areas
projected_prices = prices * 1.05

a = np.array([1.0, 2.0, 3.0])
b = np.array([2.0, 1.0, 0.0])

cosine = np.dot(a, b) / (
    np.linalg.norm(a) * np.linalg.norm(b)
)

print(price_per_sqft)
print(projected_prices)
print(cosine)
