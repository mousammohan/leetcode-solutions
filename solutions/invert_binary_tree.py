"""226. Invert Binary Tree (Easy)

Approach: DFS. Swap left and right children at every node.
Time: O(n)  Space: O(h) recursion stack
"""


def invert_tree(root):
    if root is None:
        return None
    root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
