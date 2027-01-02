"""1365. How Many Numbers Are Smaller Than the Current Number (Easy)

Approach: count smaller values for each number.
Time: O(n^2)  Space: O(n)
"""


class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        # simple counting for each value
        return [sum(1 for y in nums if y < x) for x in nums]
