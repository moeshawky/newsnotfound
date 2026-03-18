## 2024-05-18 - [Parallel Scraping `load_headlines.py`]
**Learning:** The script takes up to 7 minutes to complete synchronous scraping from multiple URLs across dozens of news categories.
**Action:** By modifying the script to parallelize `headlines_links(url_list)` across categories using `concurrent.futures.ThreadPoolExecutor(max_workers=5)`, execution speed is vastly improved without hitting rate limits. To maintain data consistency, deterministic iteration order over `all_urls.keys()` is maintained.
