
## 2024-05-20 - Parallel Web Scraping Output Order
**Learning:** Using `concurrent.futures.ThreadPoolExecutor` or similar parallelization techniques for processing dictionaries (e.g., categories mapping to URLs) causes results to return in unpredictable orders as futures complete. Simply dumping the `future.result()` directly into an output data structure breaks data consistency and ordering expectations in downstream files (like `headlines.csv`).
**Action:** Always enforce deterministic output ordering when collecting parallel task results. Create a mapping (like `future_to_category`), collect all results into a temporary structure (like `category_results`), and finally reconstruct the ordered output by iterating over the *original keys* of the source dictionary.
