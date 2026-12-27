"""1. Two Sum (Easy)

Approach: One pass with a hash map from value to index. For each
number, check whether its complement was already seen.
Time: O(n)  Space: O(n)
"""


def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []
