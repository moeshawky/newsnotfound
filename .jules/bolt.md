
## 2025-03-01 - Parallelize IO-bound web scraping in load_headlines.py
**Learning:** Sequential scraping across 31 URL categories takes ~400+ seconds (IO blocking), timing out tests/execution.
**Action:** Used `concurrent.futures.ThreadPoolExecutor` to parallelize the requests, dropping execution time to ~50s (closer to max_time rather than sum_time). Deterministic dict rebuilding is required after thread completion.
