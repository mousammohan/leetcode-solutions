"""110. Balanced Binary Tree (Easy)

Approach: DFS returning subtree height, or -1 as soon as any
node has child heights differing by more than 1.
Time: O(n)  Space: O(h)
"""


def is_balanced(root):
    def height(node):
        if node is None:
            return 0
        left = height(node.left)
        if left == -1:
            return -1
        right = height(node.right)
        if right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return height(root) != -1
