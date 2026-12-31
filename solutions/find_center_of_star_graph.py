"""1791. Find Center of Star Graph (Easy)

Approach: centre node is common to the first two edges.
Time: O(1)  Space: O(1)
"""


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # centre is common to first two edges
        first_a, first_b = edges[0]
        second_a, second_b = edges[1]
        if first_a == second_a or first_a == second_b:
            return first_a
        return first_b
