"""70. Climbing Stairs (Easy)

Approach: Fibonacci-like, keep last two counts.
Time: O(n)  Space: O(1)
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        # ways for last two steps
        one, two = 1, 1
        for _ in range(n - 1):
            one, two = two, one + two
        return two
