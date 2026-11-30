"""Integrity tests for the learning hub. Exit code 1 if anything is wrong.

Checks: 150 NeetCode + 50 SQL problems (no duplicates, files exist), 24 papers,
every internal Markdown link resolves, schedule task IDs are unique,
every top-level folder has a README, and no obvious secrets are committed.
"""
import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        errors.append(msg)


def rows(rel: str) -> list[dict]:
    with (ROOT / rel).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


dsa = rows("01-dsa/neetcode-150/problem-list.csv")
sql = rows("02-sql/leetcode-sql-50/problem-list.csv")
papers = rows("09-research-papers/paper-tracker.csv")
check(len(dsa) == 150, f"NeetCode list has {len(dsa)} rows, expected 150")
check(len(sql) == 50, f"SQL list has {len(sql)} rows, expected 50")
check(len(papers) == 24, f"paper tracker has {len(papers)} rows, expected 24")
for name, data in (("NeetCode", dsa), ("SQL", sql)):
    for field in ("id", "title", "link"):
        vals = [r[field] for r in data]
        check(len(vals) == len(set(vals)), f"{name}: duplicate {field}")
    for r in data:
        check(r["link"].startswith("https://leetcode.com/problems/"), f"{name} #{r['id']}: bad link")
        check(r["status"].strip().lower() in {"todo", "done", "solved", "completed", "revise", "in-progress", ""}, f"{name} #{r['id']}: unknown status '{r['status']}'")
        for f in ("notes_file", "solution_file"):
            check((ROOT / r[f]).exists(), f"{name} #{r['id']}: missing {r[f]}")

ids = []
for wk in sorted((ROOT / "11-daily-tracking/schedule").glob("week-*.md")):
    ids += re.findall(r"`(D\d{3}-[A-Z0-9]+)`", wk.read_text(encoding="utf-8"))
check(len(ids) == len(set(ids)), "schedule: duplicate task IDs")
check(len(list((ROOT / "11-daily-tracking/schedule").glob("week-*.md"))) == 26, "schedule: expected 26 week files")

for d in sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r"\d\d-", p.name)):
    check((d / "README.md").exists(), f"{d.name}: missing README.md")

LINK = re.compile(r"\]\(([^)\s]+)\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts:
        continue
    text = md.read_text(encoding="utf-8")
    for target in LINK.findall(text):
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path = unquote(target.split("#")[0])
        if not path:
            continue
        check((md.parent / path).resolve().exists(), f"broken link in {md.relative_to(ROOT)}: {target}")

SECRET = re.compile(r"(sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_\-]{35})")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts and f.suffix in {".md", ".py", ".sql", ".csv", ".txt", ".yml", ".json", ".env"}:
        check(not SECRET.search(f.read_text(encoding="utf-8", errors="ignore")), f"possible secret in {f.relative_to(ROOT)}")

if errors:
    print(f"❌ {len(errors)} problem(s):")
    for e in errors[:50]:
        print("  -", e)
    sys.exit(1)
print(f"✅ All checks passed: {len(dsa)} NeetCode, {len(sql)} SQL, {len(papers)} papers, {len(ids)} scheduled tasks, links OK.")
