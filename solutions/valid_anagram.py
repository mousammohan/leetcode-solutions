"""242. Valid Anagram (Easy)

Approach: Same length and same sorted letters.
Time: O(n log n)  Space: O(n)
"""


def is_anagram(s, t):
    if len(s) != len(t):
        return False
    # sorting both is simplest here
    return sorted(s) == sorted(t)
