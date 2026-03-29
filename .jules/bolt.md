
## 2026-03-29 - Deterministic Parallel Web Scraping
**Learning:** Parallelizing large web scraping tasks drastically improves execution speed but can introduce non-deterministic ordering of data keys, which might inadvertently lead to consistency bugs or data ordering issues down the line.
**Action:** Always map results back to their original ordered structure (e.g., iterating through the initial `.keys()`) when using `ThreadPoolExecutor.map` or storing futures, and keep `max_workers` conservative (e.g., 5) to prevent rate-limiting or network-level timeouts (like DNS resolution errors) when scraping external news websites.
