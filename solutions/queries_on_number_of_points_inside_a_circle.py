"""1828. Queries on Number of Points Inside a Circle (Medium)

Approach: check squared distance for each point and query.
Time: O(p*q)  Space: O(q)
"""


class Solution:
    def countPoints(self, points: list[list[int]], queries: list[list[int]]) -> list[int]:
        ans = []
        for cx, cy, r in queries:
            cnt = sum(1 for x, y in points if (x - cx) ** 2 + (y - cy) ** 2 <= r * r)
            ans.append(cnt)
        return ans
