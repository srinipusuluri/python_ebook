"""Lesson 18: Decorators."""

from functools import wraps
from time import perf_counter

def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            print(f"{func.__name__}: {perf_counter()-start:.4f}s")
    return wrapper

@timed
def process_documents(count):
    return [f"document-{i}" for i in range(count)]

print(len(process_documents(10000)))
