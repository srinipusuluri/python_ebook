"""Lesson 19: APIs and JSON."""

import requests

url = "https://api.example.com/accounts"
headers = {"Authorization": "Bearer YOUR_TOKEN"}

try:
    response = requests.get(
        url,
        headers=headers,
        params={"limit": 50},
        timeout=20
    )
    response.raise_for_status()
    payload = response.json()
    for account in payload.get("records", []):
        print(account.get("name"))
except requests.Timeout:
    print("Request timed out")
except requests.HTTPError as exc:
    print("HTTP failure:", exc)
except requests.RequestException as exc:
    print("Network/API failure:", exc)
