## 2024-05-18 - [Parallel Scrape]
**Learning:** `load_headlines.py` does sequential scraping over a large number of URLs, taking over ~5 minutes to execute. We should parallelize the scraping using `ThreadPoolExecutor`.
**Action:** Use `ThreadPoolExecutor` to execute multiple `headlines_links(url_list)` in parallel. But `max_workers` should be kept low (e.g., 5) and we must ensure deterministic output order to avoid data consistency regressions.
