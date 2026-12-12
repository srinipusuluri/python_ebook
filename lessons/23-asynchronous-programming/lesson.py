"""Lesson 23: Asynchronous Programming."""

import asyncio
import httpx

async def fetch(client, url):
    response = await client.get(url, timeout=15)
    response.raise_for_status()
    return url, response.status_code

async def main():
    urls = [
        "https://example.com",
        "https://www.python.org"
    ]
    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(
            *(fetch(client, url) for url in urls),
            return_exceptions=True
        )
        print(results)

asyncio.run(main())
