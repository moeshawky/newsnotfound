## 2024-04-04 - Global Execution Blocking Imports
**Learning:** Global execution of heavy I/O tasks like scraping in `load_headlines.py` not only blocks imports but also risks overwriting production data in `data/`. Sequential execution of ~30 categories was a major I/O bottleneck.
**Action:** When parallelizing I/O-bound scraping with ThreadPoolExecutor, wrap it in an `if __name__ == "__main__":` block, keep `max_workers` low (e.g., 5) to avoid rate limits, and enforce deterministic output order using original URL keys.
