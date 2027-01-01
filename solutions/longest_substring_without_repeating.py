"""3. Longest Substring Without Repeating Characters (Medium)

Approach: sliding window with a set of characters in the window.
Time: O(n)  Space: O(n)
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        left = 0
        best = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            best = max(best, right - left + 1)
        return best
