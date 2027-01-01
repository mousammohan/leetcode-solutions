"""278. First Bad Version (Easy)

Approach: binary search for the first bad version.
Time: O(log n)  Space: O(1)
"""


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # binary search for the first bad one
        left, right = 1, n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
