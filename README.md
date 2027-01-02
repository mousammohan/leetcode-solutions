# LeetCode Solutions

Python solutions by **mousammohan** on LeetCode: https://leetcode.com/u/mousammohan/

**Dashboard:** https://mousammohan.github.io/leetcode-solutions/

> All 39 solutions listed below are **Accepted** on LeetCode.
>
> LeetCode profile total: **48 Solved** — Easy **33**, Medium **13**, Hard **2**. The profile total 48 includes earlier solved problems beyond the 39 in this repo.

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

| 53 | Maximum Subarray | Medium | Accepted | Kadane running sum | O(n) | O(1) |
| 344 | Reverse String | Easy | Accepted | Swap from both ends | O(n) | O(1) |
| 283 | Move Zeroes | Easy | Accepted | Write non-zeroes first | O(n) | O(1) |
| 136 | Single Number | Easy | Accepted | XOR, pairs cancel | O(n) | O(1) |
| 3530 | Maximum Profit from Valid Topological Order in DAG | Hard | Accepted | DP over subsets | O(n * 2^n) | O(2^n) |

| 2053 | Kth Distinct String in an Array | Easy | Accepted | Frequency count, keep unique words | O(n) | O(n) |
| 238 | Product of Array Except Self | Medium | Accepted | Prefix then suffix products | O(n) | O(1) |
| 70 | Climbing Stairs | Easy | Accepted | Keep last two counts | O(n) | O(1) |
| 49 | Group Anagrams | Medium | Accepted | Group by sorted letters | O(n * m log m) | O(n * m) |
| 383 | Ransom Note | Easy | Accepted | Compare letter counts | O(n + m) | O(1) |

| 1791 | Find Center of Star Graph | Easy | Accepted | Common node in first two edges | O(1) | O(1) |
| 88 | Merge Sorted Array | Easy | Accepted | Combine real values, sort, copy back | O((m+n) log(m+n)) | O(m+n) |
| 11 | Container With Most Water | Medium | Accepted | Two pointers, move shorter side | O(n) | O(1) |
| 15 | 3Sum | Medium | Accepted | Sort + two pointers, skip duplicates | O(n^2) | O(1) |
| 14 | Longest Common Prefix | Easy | Accepted | Shrink first word until it fits all | O(n*m) | O(1) |

| 278 | First Bad Version | Easy | Accepted | Binary search first bad | O(log n) | O(1) |
| 34 | Find First and Last Position of Element in Sorted Array | Medium | Accepted | Bisect both sides | O(log n) | O(1) |
| 2089 | Find Target Indices After Sorting Array | Easy | Accepted | Sort, collect indices | O(n log n) | O(n) |
| 3 | Longest Substring Without Repeating Characters | Medium | Accepted | Sliding window set | O(n) | O(n) |
| 13 | Roman to Integer | Easy | Accepted | Subtract smaller before bigger | O(n) | O(1) |

| 1796 | Second Largest Digit in a String | Easy | Accepted | Distinct digits, second largest | O(n) | O(1) |
| 1365 | How Many Numbers Are Smaller Than the Current Number | Easy | Accepted | Count smaller values | O(n^2) | O(n) |
| 1710 | Maximum Units on a Truck | Easy | Accepted | Greedy by units per box | O(n log n) | O(1) |
| 1828 | Queries on Number of Points Inside a Circle | Medium | Accepted | Squared distance check | O(p*q) | O(q) |
| 1894 | Find the Student that Will Replace the Chalk | Medium | Accepted | Modulo full rounds, then walk | O(n) | O(1) |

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
