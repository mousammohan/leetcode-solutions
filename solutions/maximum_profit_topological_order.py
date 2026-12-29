"""3530. Maximum Profit from Valid Topological Order in DAG (Hard)

Approach: DP over subsets - dp[mask] is best profit after taking
nodes in mask, only adding a node when its prerequisites are in mask.
Time: O(n * 2^n)  Space: O(2^n)
"""


def max_profit(n, edges, score):
    pre = [0] * n
    for u, v in edges:
        pre[v] |= 1 << u
    size = 1 << n
    dp = [-1] * size
    dp[0] = 0
    for mask in range(size):
        if dp[mask] < 0:
            continue
        pos = bin(mask).count("1") + 1
        for v in range(n):
            if mask & (1 << v):
                continue
            if mask & pre[v] != pre[v]:
                continue
            nxt = mask | (1 << v)
            dp[nxt] = max(dp[nxt], dp[mask] + score[v] * pos)
    return dp[size - 1]
