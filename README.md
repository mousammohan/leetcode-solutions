# LeetCode Solutions

Python solutions by **mousammohan** on LeetCode: https://leetcode.com/u/mousammohan/

**Dashboard:** https://mousammohan.github.io/leetcode-solutions/

> All 14 solutions listed below are **Accepted** on LeetCode.
>
> LeetCode profile total: **23 Solved** — Easy **18**, Medium **4**, Hard **1**. The profile total 23 includes earlier solved problems beyond the 14 in this repo.

## How I solve

- Python solutions.
- Weekly Contest 535: registered, Sunday 3 Jan 2027, 8:00 AM IST.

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
| 3894 | Traffic Signal Color | Easy | Accepted | Check timer ranges | O(1) | O(1) |
| 217 | Contains Duplicate | Easy | Accepted | Set of seen numbers | O(n) | O(n) |
| 242 | Valid Anagram | Easy | Accepted | Sort both strings | O(n log n) | O(n) |
| 167 | Two Sum II - Input Array Is Sorted | Medium | Accepted | Two pointers | O(n) | O(1) |

Each file in `solutions/` contains the problem name, approach, complexity, and the solution code.

## Run the tests

```bash
python3 tests/run_tests.py
```


## Features & tech stack
- Python solutions with approach and time/space complexity in every file
- Local test runner (`tests/run_tests.py`)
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
