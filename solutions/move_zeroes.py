"""283. Move Zeroes (Easy)

Approach: Write non-zeroes first, fill rest with zeroes.
Time: O(n)  Space: O(1)
"""


def move_zeroes(nums):
    pos = 0
    for num in nums:
        if num != 0:
            nums[pos] = num
            pos += 1
    while pos < len(nums):
        nums[pos] = 0
        pos += 1
