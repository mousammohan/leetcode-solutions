"""53. Maximum Subarray (Medium)

Approach: Kadane - keep running sum, restart if it drags us down.
Time: O(n)  Space: O(1)
"""


def max_sub_array(nums):
    cur = nums[0]
    ans = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        ans = max(ans, cur)
    return ans
