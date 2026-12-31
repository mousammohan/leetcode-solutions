"""14. Longest Common Prefix (Easy)

Approach: shrink the first word until every word starts with it.
Time: O(n*m)  Space: O(1)
"""


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
                if prefix == "":
                    return ""
        return prefix
