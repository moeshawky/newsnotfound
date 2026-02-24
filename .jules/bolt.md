## 2025-05-24 - Parallelizing Scraper
**Learning:** Sequential network requests in a loop over many items (30+ categories) is a major bottleneck in `load_headlines.py`. Parallelizing with `ThreadPoolExecutor` provided a massive speedup (simulated ~10x) with minimal code changes. This pattern should be applied to other scraping scripts if possible.
**Action:** Always check for sequential I/O operations in loops and consider `ThreadPoolExecutor` or `asyncio` for easy wins.
