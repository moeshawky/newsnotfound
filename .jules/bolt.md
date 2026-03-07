## 2024-05-24 - load_headlines.py test suite side-effects
**Learning:** Testing `load_headlines.py` manually rewrites all production data within `data/` because the file has side effects.
**Action:** When working on this file, ensure to create a backup of `data/` before running manually or use `unittest.mock.patch` extensively to intercept the actual file writes or HTTP calls.

## 2024-05-24 - Rate limiting in scraping logic
**Learning:** Target scraping sites enforce strict rate limits or DNS query limits. Running a `ThreadPoolExecutor` unbounded triggers failures immediately.
**Action:** Always constrain `max_workers` to a low number (e.g., 5) when performing network-bound scraping tasks in this codebase.
