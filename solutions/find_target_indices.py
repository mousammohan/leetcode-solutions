"""2089. Find Target Indices After Sorting Array (Easy)

Approach: sort, then collect matching indices.
Time: O(n log n)  Space: O(n)
"""


class Solution:
    def targetIndices(self, nums: list[int], target: int) -> list[int]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if nums[i] == target:
                result.append(i)
        return result
