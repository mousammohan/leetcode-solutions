"""1894. Find the Student that Will Replace the Chalk (Medium)

Approach: skip full rounds with modulo, then walk once.
Time: O(n)  Space: O(1)
"""


class Solution:
    def chalkReplacer(self, chalk: list[int], k: int) -> int:
        k = k % sum(chalk)  # skip full rounds
        for i, need in enumerate(chalk):
            if k < need:
                return i
            k -= need
        return 0
