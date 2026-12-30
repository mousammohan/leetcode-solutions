"""238. Product of Array Except Self (Medium)

Approach: prefix products, then multiply suffix products.
Time: O(n)  Space: O(1) extra
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # left products first, then right side
        ans = [1] * len(nums)
        pref = 1
        for i in range(len(nums)):
            ans[i] = pref
            pref *= nums[i]
        suff = 1
        for i in range(len(nums) - 1, -1, -1):
            ans[i] *= suff
            suff *= nums[i]
        return ans
