# Scripts

| Script | What it does |
|---|---|
| `update_dashboard.py` | Rebuilds TODAY.md, PROGRESS.md, queues and README stats. Runs automatically on every push (GitHub Actions). |
| `check_repo.py` | Integrity tests: 150/50 problems, no duplicates, all internal links resolve, schedule IDs unique. |

Both use only the Python standard library: `python scripts/check_repo.py`
