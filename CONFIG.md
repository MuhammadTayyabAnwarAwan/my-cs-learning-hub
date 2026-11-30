# ⚙️ CONFIG

Change these values and push; the dashboard follows them.

```config
start_date: 2026-12-01        # Day 001. Dates in TODAY.md are calculated from this.
today_dsa_count: 1            # how many next NeetCode problems TODAY.md shows
today_sql_count: 1            # how many next SQL problems TODAY.md shows on SQL days
timezone_note: PKT (UTC+5)
```

## What you can safely change
| Want to… | Do this |
|---|---|
| Start later | change `start_date` |
| Do 2 DSA problems a day | set `today_dsa_count: 2` |
| Skip a task forever | tick it and write `(skipped)` after it in the week file |
| Change a project | edit the project's README; keep the ID |

## Sources of truth (edit only these)
| What | File |
|---|---|
| DSA status | `01-dsa/neetcode-150/problem-list.csv` |
| SQL status | `02-sql/leetcode-sql-50/problem-list.csv` |
| Paper status | `09-research-papers/paper-tracker.csv` |
| Everything else | tick `[x]` in `11-daily-tracking/schedule/week-XX.md` |

Generated (never edit): `TODAY.md`, `PROGRESS.md`, `daily-queue.md`, `progress.md`, README stats block.
