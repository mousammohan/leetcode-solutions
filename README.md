# LeetCode Solutions

Python solutions by **mousammohan** on LeetCode: https://leetcode.com/u/mousammohan/

**Dashboard:** https://mousammohan.github.io/leetcode-solutions/

> **Verified 27 Dec 2026:** All 10 solutions listed below were local-tested, Run-tested on LeetCode, then Submitted and **Accepted** on LeetCode.
>
> LeetCode profile total: **19/4156 Solved** — Easy **15/983**, Medium **3/2168**, Hard **1/1005**. The profile total 19 includes earlier solved problems beyond the 10 in this repo.

## Daily rule

- Exactly **3 problems per day**, Python only.
- Always check code and run tests before submitting; on LeetCode, Run first, Submit only after tests pass.
- One of the daily 3 is the Daily Challenge, plus daily check-in, to earn LeetCoins toward **7200**.
- Weekly Contest 535: registered, Sunday 3 Jan 2027, 8:00 AM IST.
- LeetHub v2 could not install in the cloud browser (Chrome Web Store switch-to-Chrome / stuck processing), so GitHub push is the sync to this repo.

## Problems — Accepted on LeetCode

| # | Problem | Difficulty | Status | Approach | Time | Space |
|---|---------|------------|--------|----------|------|-------|
| 1 | Two Sum | Easy | Accepted | Hash map of value -> index | O(n) | O(n) |
| 20 | Valid Parentheses | Easy | Accepted | Stack | O(n) | O(n) |
| 21 | Merge Two Sorted Lists | Easy | Accepted | Dummy head, two pointers | O(n+m) | O(1) |
| 121 | Best Time to Buy and Sell Stock | Easy | Accepted | Track min price so far | O(n) | O(1) |
| 125 | Valid Palindrome | Easy | Accepted | Two pointers, skip non-alphanumeric | O(n) | O(1) |
| 226 | Invert Binary Tree | Easy | Accepted | DFS swap children | O(n) | O(h) |
| 704 | Binary Search | Easy | Accepted | Classic binary search | O(log n) | O(1) |
| 733 | Flood Fill | Easy | Accepted | DFS/BFS on grid | O(n*m) | O(n*m) |
| 235 | Lowest Common Ancestor of a BST | Medium | Accepted | Walk down using BST ordering | O(h) | O(1) |
| 110 | Balanced Binary Tree | Easy | Accepted | DFS returning height or -1 | O(n) | O(h) |

Each file in `solutions/` contains the problem name, approach, complexity, and the solution code.

## Run the tests

```bash
python3 tests/run_tests.py
```

Local tests run before every LeetCode submission.

## Features & tech stack
- Python solutions with approach and time/space complexity in every file
- Local test runner (`tests/run_tests.py`) — tests run before every submission
- Live dashboard with solved counts, topics and recent solutions
- Tech stack: Python, HTML/CSS/JavaScript dashboard, GitHub Pages

## Installation / setup
```bash
git clone https://github.com/mousammohan/leetcode-solutions.git
cd leetcode-solutions
python3 tests/run_tests.py
```
Open `index.html` locally for the dashboard, or use the live demo below.

## Live demo
Dashboard: [https://mousammohan.github.io/leetcode-solutions/](https://mousammohan.github.io/leetcode-solutions/)
LeetCode profile: [https://leetcode.com/u/mousammohan/](https://leetcode.com/u/mousammohan/)
