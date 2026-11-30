# 👋 START HERE

**Every day, do exactly this. No planning needed.**

```
1. Open TODAY.md          → see today's problems, tasks, project milestone and paper
2. Learn / solve / build  → write code + notes in the linked files
3. Update                 → CSV: todo → done (+ date)   ·   week file: [ ] → [x]
4. Commit                 → the dashboard refreshes itself for tomorrow
```

## The 4 links you need
| | |
|---|---|
| 📅 [TODAY.md](TODAY.md) | What to do now |
| 📊 [PROGRESS.md](PROGRESS.md) | How far you are |
| 🗺️ [ROADMAP.md](ROADMAP.md) | The 6-month plan |
| ⚙️ [CONFIG.md](CONFIG.md) | Start date and settings |

## How to update from the GitHub website (no Git needed)
1. **Mark a problem done:** open `01-dsa/neetcode-150/problem-list.csv` → ✏️ → change `todo` to `done`, put the date in `completed_on` → *Commit changes*.
2. **Tick a task:** click the "Today's plan" link in TODAY.md → ✏️ → change `- [ ]` to `- [x]` → *Commit changes*.
3. **Add code:** open the problem/project folder → *Add file* → *Upload files* or *Create new file*.

## How to work locally (recommended for coding)
```bash
git clone https://github.com/MuhammadTayyabAnwarAwan/my-cs-learning-hub.git
cd my-cs-learning-hub
git pull                             # always first: the bot updates TODAY.md after each push
python scripts/update_dashboard.py   # optional: refresh TODAY.md locally
git add -A && git commit -m "Day 001: Contains Duplicate, networking models" && git push
```

## Missed days?
Nothing breaks. TODAY.md shows the **first day that still has unticked tasks** and the **next unsolved problem in order**. Just continue.

## Folder map
| Folder | What's inside |
|---|---|
| [01-dsa](01-dsa/README.md) | NeetCode 150: every problem pre-created with notes + `.py` file |
| [02-sql](02-sql/README.md) | LeetCode SQL 50: every problem pre-created + advanced SQL |
| [03-system-design](03-system-design/README.md) | 29 topics and case studies in order |
| [04-oop](04-oop/README.md) | 17 concepts with Python + C# examples |
| [05-cs-core](05-cs-core/README.md) | 11 subjects with checklists, interview Qs, exam prep |
| [06-computer-vision](06-computer-vision/README.md) | 16 projects (CV-001 → CV-016) |
| [07-nlp](07-nlp/README.md) | 9 projects (NLP-001 → NLP-009) |
| [08-llm-generative-ai](08-llm-generative-ai/README.md) | 14 projects (LLM-001 → LLM-014) |
| [09-research-papers](09-research-papers/README.md) | 24 verified papers, notes, reviews, ideas |
| [10-cybersecurity](10-cybersecurity/README.md) | Advent of Cyber/Networking, Linux, web security, labs |
| [11-daily-tracking](11-daily-tracking/README.md) | The 26-week schedule + reviews |
| [12-resources](12-resources/README.md) | Courses, docs, datasets, repos |
| [templates](templates/README.md) | 20 reusable templates |
