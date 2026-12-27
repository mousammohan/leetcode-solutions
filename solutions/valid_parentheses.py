"""20. Valid Parentheses (Easy)

Approach: Stack. Push opening brackets; a closing bracket must
match the top of the stack. Valid only if the stack ends empty.
Time: O(n)  Space: O(n)
"""


def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif not stack or stack.pop() != pairs[ch]:
            return False
    return not stack
