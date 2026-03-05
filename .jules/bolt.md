
## 2026-03-05 - Enforcing Deterministic Output in Parallel Mapping Operations
**Learning:** Parallel execution via `ThreadPoolExecutor` processes data non-deterministically, destroying original dictionary/list ordering. When processing dictionary keys sequentially and writing them to row-based datasets (like CSV headers), order matters deeply.
**Action:** Always buffer parallel execution results into an intermediate data structure, then explicitly iterate over the initial ordered structure (e.g., `for key in original_dict.keys(): output = results[key]`) to enforce deterministic processing order for subsequent sequential tasks.
