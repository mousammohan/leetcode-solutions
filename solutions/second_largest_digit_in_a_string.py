"""1796. Second Largest Digit in a String (Easy)

Approach: distinct digits, take second largest.
Time: O(n)  Space: O(1)
"""


class Solution:
    def secondHighest(self, s: str) -> int:
        # collect distinct digits
        nums = sorted({int(ch) for ch in s if ch.isdigit()})
        return nums[-2] if len(nums) > 1 else -1
