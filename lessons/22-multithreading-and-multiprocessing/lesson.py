"""Lesson 22: Multithreading and Multiprocessing."""

from concurrent.futures import ThreadPoolExecutor
import requests

urls = [
    "https://example.com",
    "https://www.python.org",
    "https://www.wikipedia.org"
]

def fetch(url):
    response = requests.get(url, timeout=15)
    return url, response.status_code

with ThreadPoolExecutor(max_workers=3) as executor:
    for result in executor.map(fetch, urls):
        print(result)
