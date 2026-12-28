"""217. Contains Duplicate (Easy)

Approach: Keep a set of numbers seen so far; a repeat means duplicate.
Time: O(n)  Space: O(n)
"""


def contains_duplicate(nums):
    # remember numbers seen so far
    seen = set()
    for n in nums:
        if n in seen:
            return True
        seen.add(n)
    return False
