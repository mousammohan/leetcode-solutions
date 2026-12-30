"""2053. Kth Distinct String in an Array (Easy)

Approach: count frequencies, keep words seen once.
Time: O(n)  Space: O(n)
"""


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        # count each word first
        from collections import Counter
        freq = Counter(arr)
        uniq = [w for w in arr if freq[w] == 1]
        return uniq[k - 1] if len(uniq) >= k else ""
