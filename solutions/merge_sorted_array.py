"""88. Merge Sorted Array (Easy)

Approach: take the real values from both arrays, sort, copy back.
Time: O((m+n) log(m+n))  Space: O(m+n)
"""


class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        # take real values only, then copy back
        merged = nums1[:m] + nums2[:n]
        merged.sort()
        for idx in range(m + n):
            nums1[idx] = merged[idx]
