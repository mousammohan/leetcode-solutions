"""383. Ransom Note (Easy)

Approach: compare letter counts.
Time: O(n + m)  Space: O(1)
"""


class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        # need enough of every letter
        from collections import Counter
        need = Counter(ransomNote)
        have = Counter(magazine)
        return all(have[ch] >= cnt for ch, cnt in need.items())
