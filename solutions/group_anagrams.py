"""49. Group Anagrams (Medium)

Approach: group by sorted letters.
Time: O(n * m log m)  Space: O(n * m)
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # sorted letters will be same for anagrams
        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            groups.setdefault(key, []).append(word)
        return list(groups.values())
