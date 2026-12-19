import asyncio
import time

import httpx

URL = "https://postman-echo.com/delay/1"
COUNT = 20


def make_urls(base: str, count: int) -> list[str]:
    return [f"{base}?page={i}" for i in range(1, count + 1)]


def fetch_all_sync(urls: list[str]) -> list[int]:
    statuses: list[int] = []
    with httpx.Client(timeout=30) as client:
        for url in urls:
            response = client.get(url)
            statuses.append(response.status_code)
    return statuses


async def fetch_one(client: httpx.AsyncClient, url: str) -> int:
    response = await client.get(url)
    return response.status_code


async def fetch_all_async(urls: list[str]) -> list[int]:
    async with httpx.AsyncClient(timeout=30) as client:
        tasks = [fetch_one(client, url) for url in urls]
        return await asyncio.gather(*tasks)


def main() -> None:
    urls = make_urls(URL, COUNT)

    start = time.perf_counter()
    sync_statuses = fetch_all_sync(urls)
    sync_time = time.perf_counter() - start

    start = time.perf_counter()
    async_statuses = asyncio.run(fetch_all_async(urls))
    async_time = time.perf_counter() - start

    print(f"Sync:  {sync_time:.1f} s, OK {sync_statuses.count(200)}/{COUNT}")
    print(f"Async: {async_time:.1f} s, OK {async_statuses.count(200)}/{COUNT}")
    print(f"Speedup: {sync_time / async_time:.1f}x")


if __name__ == "__main__":
    main()