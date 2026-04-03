## 2024-04-02 - [Parallel Web Scraping in load_headlines.py]
**Learning:** Sequential scraping of multiple categories from numerous news domains in `load_headlines.py` causes significant bottlenecks due to high network I/O latency. Wrapping the iterative sequential `headlines_links(url_list)` loop into `concurrent.futures.ThreadPoolExecutor` significantly boosts script execution speed.
**Action:** Use `ThreadPoolExecutor` with a low `max_workers` (e.g., 5) to balance parallel execution benefits with minimizing the risk of getting rate-limited or IP-blocked by news site servers.
