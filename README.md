# async-scraper-bench

Benchmark of synchronous vs asynchronous fetching of 20 web pages in Python.

## Results

Each request hits `postman-echo.com/delay/1`, which responds after a 1-second delay.

| Method | Time |
|---|---|
| Synchronous (httpx.Client) | 24.5 s |
| Asynchronous (httpx.AsyncClient + asyncio.gather) | 1.7 s |

**Speedup: 14.6x.** The sync version waits for each response before sending the next request, so the delays add up. The async version sends all requests concurrently, so the total time is close to a single request.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## What I learned

- async/await, the event loop and asyncio.gather
- httpx: sync and async clients
- Python type hints, checked with mypy
