
## 2025-02-17 - Parallelized web scraping in load_headlines.py
**Learning:** Sequential web scraping of numerous categories (over 30!) with the Requests library is heavily I/O bound.
**Action:** Used `concurrent.futures.ThreadPoolExecutor` to perform requests concurrently. Mapped tasks to categories to preserve exact deterministic list ordering to avoid messing with expected output schema downstream. Wrapped entrypoint code in `if __name__ == '__main__':` block.
