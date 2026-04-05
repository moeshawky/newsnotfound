
## 2024-04-05 - Safe Parallelization of Web Scraping
**Learning:** In architectures reliant on iterating through a dictionary of URLs to scrape sites sequentially, parallelization significantly improves speed but disrupts deterministic mapping if results are appended asynchronously. `ThreadPoolExecutor` with a low `max_workers` (e.g., 5) is ideal to prevent DNS or rate limit failures.
**Action:** When parallelizing mapping tasks, capture futures in a dictionary associated with their original keys, then iterate over the original dictionary's keys to process the results in deterministically sorted order. Keep `max_workers` low for external requests.
