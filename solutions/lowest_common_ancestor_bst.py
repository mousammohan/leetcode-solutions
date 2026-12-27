"""235. Lowest Common Ancestor of a Binary Search Tree (Medium)

Approach: Walk down from the root. If both values are smaller go
left, if both are larger go right; otherwise this node is the LCA.
Time: O(h)  Space: O(1)
"""


def lowest_common_ancestor(root, p, q):
    node = root
    while node:
        if p.val < node.val and q.val < node.val:
            node = node.left
        elif p.val > node.val and q.val > node.val:
            node = node.right
        else:
            return node
    return None
