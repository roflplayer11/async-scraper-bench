import httpx

def make_urls(base: str, count: int) -> list[str]:
    return [f'{base}?page={i}' for i in range(1, count + 1)]

def average(times: list[float]) -> float:
    return sum(times) / len(times)

def find_slowest(results: dict[str, float]) -> str | None:
    if not results:
        return None
    return max(results, key=lambda url: results[url])

if __name__ == "__main__":
    urls = make_urls("https://httpbin.org/get", 5)
    print(urls)
    print(average(["abc"]))
    print(find_slowest({"a.com": 0.5, "b.com": 1.3}))