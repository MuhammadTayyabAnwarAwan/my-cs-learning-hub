# NeetCode 150

The complete [NeetCode 150](https://neetcode.io/practice), **all 150 problems pre-loaded in NeetCode's own order** (taken from NeetCode's official data file in [neetcode-gh/leetcode](https://github.com/neetcode-gh/leetcode)). This is *not* LeetCode's separate "Top Interview 150" plan.

## How to use (2 minutes)
1. Open [daily-queue.md](daily-queue.md): the top problem is today's problem.
2. Open its notes file (link in the queue), watch the NeetCode video only if stuck for 25+ minutes.
3. Write your solution in the matching `.py` file and fill the notes.
4. In [problem-list.csv](problem-list.csv) change `todo` → `done`, add `completed_on` (YYYY-MM-DD). If it was hard, set `revision` to `needed`.
5. Commit. The dashboard updates itself.

Missed a day? Nothing breaks: the queue always shows the **next unsolved** problem in order.

## Files
| File | Purpose |
|---|---|
| [problem-list.csv](problem-list.csv) | **Source of truth**: all 150 problems and your status |
| [daily-queue.md](daily-queue.md) | Next 10 unsolved (auto-generated) |
| [progress.md](progress.md) | Topic-wise % (auto-generated) |
| [topics/](topics/) | 18 topic folders, one `.md` notes file + one `.py` file per problem |

## Topics (official order)
| # | Topic | Problems |
|---|---|---|
| 01 | [Arrays & Hashing](topics/01-arrays-hashing/README.md) | 9 |
| 02 | [Two Pointers](topics/02-two-pointers/README.md) | 5 |
| 03 | [Sliding Window](topics/03-sliding-window/README.md) | 6 |
| 04 | [Stack](topics/04-stack/README.md) | 7 |
| 05 | [Binary Search](topics/05-binary-search/README.md) | 7 |
| 06 | [Linked List](topics/06-linked-list/README.md) | 11 |
| 07 | [Trees](topics/07-trees/README.md) | 15 |
| 08 | [Tries](topics/08-tries/README.md) | 3 |
| 09 | [Heap / Priority Queue](topics/09-heap-priority-queue/README.md) | 7 |
| 10 | [Backtracking](topics/10-backtracking/README.md) | 9 |
| 11 | [Graphs](topics/11-graphs/README.md) | 13 |
| 12 | [Advanced Graphs](topics/12-advanced-graphs/README.md) | 6 |
| 13 | [1-D Dynamic Programming](topics/13-1-d-dynamic-programming/README.md) | 12 |
| 14 | [2-D Dynamic Programming](topics/14-2-d-dynamic-programming/README.md) | 11 |
| 15 | [Greedy](topics/15-greedy/README.md) | 8 |
| 16 | [Intervals](topics/16-intervals/README.md) | 6 |
| 17 | [Math & Geometry](topics/17-math-geometry/README.md) | 8 |
| 18 | [Bit Manipulation](topics/18-bit-manipulation/README.md) | 7 |

## Weekly target
6 problems per week (Days 1–5 and 7 of each week; Sunday is for revision). This finishes all 150 in about 25 weeks.

## Problems that need LeetCode Premium
Seven problems (Encode and Decode Strings, Walls and Gates, Graph Valid Tree, Number of Connected Components, Alien Dictionary, Meeting Rooms, Meeting Rooms II) are Premium on LeetCode. Solve their free versions on [neetcode.io/practice](https://neetcode.io/practice). They are marked `premium=yes` in the CSV.
