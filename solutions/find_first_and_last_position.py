"""34. Find First and Last Position of Element in Sorted Array (Medium)

Approach: bisect for the leftmost and rightmost insertion points.
Time: O(log n)  Space: O(1)
"""

import bisect


class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        # bisect gives the insertion point on each side
        start = bisect.bisect_left(nums, target)
        end = bisect.bisect_right(nums, target) - 1
        if start < len(nums) and nums[start] == target:
            return [start, end]
        return [-1, -1]
