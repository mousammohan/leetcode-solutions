# LeetCode Solutions

Solutions to classic LeetCode problems, written in Python.

**Dashboard:** https://mousammohan.github.io/leetcode-solutions/  
(Enable GitHub Pages from the `main` branch root if the link is not live yet.)

> **Honest note:** These solutions were written and tested locally.
> They have **not** been submitted to, or verified as accepted on,
> LeetCode under any account. No LeetCode submission is claimed here.

## Problems

| # | Problem | Difficulty | Approach | Time | Space |
|---|---------|------------|----------|------|-------|
| 1 | Two Sum | Easy | Hash map of value -> index | O(n) | O(n) |
| 20 | Valid Parentheses | Easy | Stack | O(n) | O(n) |
| 21 | Merge Two Sorted Lists | Easy | Dummy head, two pointers | O(n+m) | O(1) |
| 121 | Best Time to Buy and Sell Stock | Easy | Track min price so far | O(n) | O(1) |
| 125 | Valid Palindrome | Easy | Two pointers, skip non-alphanumeric | O(n) | O(1) |
| 226 | Invert Binary Tree | Easy | DFS swap children | O(n) | O(h) |
| 704 | Binary Search | Easy | Classic binary search | O(log n) | O(1) |
| 733 | Flood Fill | Easy | DFS/BFS on grid | O(n*m) | O(n*m) |
| 235 | Lowest Common Ancestor of a BST | Medium | Walk down using BST ordering | O(h) | O(1) |
| 110 | Balanced Binary Tree | Easy | DFS returning height or -1 | O(n) | O(h) |

Each file in `solutions/` contains the problem name, approach,
complexity, and the solution code.

## Run the tests

```bash
python3 -m pytest tests/ -v
# or without pytest:
python3 tests/run_tests.py
```

Tests are local checks based on the examples from each problem
statement. Passing them does not mean a solution was accepted
on LeetCode.
