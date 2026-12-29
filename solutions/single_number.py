"""136. Single Number (Easy)

Approach: XOR - pairs cancel out.
Time: O(n)  Space: O(1)
"""


def single_number(nums):
    res = 0
    for n in nums:
        res ^= n  # pairs cancel out
    return res
