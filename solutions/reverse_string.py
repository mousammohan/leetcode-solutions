"""344. Reverse String (Easy)

Approach: Swap from both ends.
Time: O(n)  Space: O(1)
"""


def reverse_string(s):
    i, j = 0, len(s) - 1
    while i < j:  # swap from both ends
        s[i], s[j] = s[j], s[i]
        i += 1
        j -= 1
