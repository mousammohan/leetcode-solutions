"""Local tests based on each problem's published examples.

Run: python3 tests/run_tests.py
These are local checks only; no LeetCode submission is claimed.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

from solutions.two_sum import two_sum
from solutions.valid_parentheses import is_valid
from solutions.merge_two_sorted_lists import ListNode, merge_two_lists
from solutions.best_time_to_buy_and_sell_stock import max_profit
from solutions.valid_palindrome import is_palindrome
from solutions.tree_node import TreeNode
from solutions.invert_binary_tree import invert_tree
from solutions.binary_search import search
from solutions.flood_fill import flood_fill
from solutions.lowest_common_ancestor_bst import lowest_common_ancestor
from solutions.balanced_binary_tree import is_balanced
from solutions.contains_duplicate import contains_duplicate
from solutions.valid_anagram import is_anagram
from solutions.two_sum_ii import two_sum as two_sum_ii
from solutions.traffic_signal_color import traffic_signal
from solutions.maximum_subarray import max_sub_array
from solutions.reverse_string import reverse_string
from solutions.move_zeroes import move_zeroes
from solutions.single_number import single_number
from solutions.maximum_profit_topological_order import max_profit as topo_max_profit
from solutions.kth_distinct_string_in_an_array import Solution as KthDistinct
from solutions.product_of_array_except_self import Solution as ProductExcept
from solutions.climbing_stairs import Solution as ClimbingStairs
from solutions.group_anagrams import Solution as GroupAnagrams
from solutions.ransom_note import Solution as RansomNote
from solutions.find_center_of_star_graph import Solution as StarGraph
from solutions.merge_sorted_array import Solution as MergeSorted
from solutions.container_with_most_water import Solution as MostWater
from solutions.three_sum import Solution as ThreeSum
from solutions.longest_common_prefix import Solution as CommonPrefix
from solutions.find_first_and_last_position import Solution as SearchRange
from solutions.find_target_indices import Solution as TargetIndices
from solutions.longest_substring_without_repeating import Solution as LongestSubstring
from solutions.roman_to_integer import Solution as RomanToInt
import solutions.first_bad_version as fbv_module
from solutions.second_largest_digit_in_a_string import Solution as SecondLargestDigit
from solutions.how_many_numbers_are_smaller_than_the_current_number import Solution as SmallerNumbers
from solutions.maximum_units_on_a_truck import Solution as MaximumUnits
from solutions.queries_on_number_of_points_inside_a_circle import Solution as CountPoints
from solutions.find_the_student_that_will_replace_the_chalk import Solution as ChalkReplacer


def to_list(vals):
    dummy = ListNode()
    tail = dummy
    for v in vals:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def from_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def level_order(root):
    if root is None:
        return []
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            queue.extend([node.left, node.right])
    while out and out[-1] is None:
        out.pop()
    return out


def run():
    # Two Sum
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    # Valid Parentheses
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    # Merge Two Sorted Lists
    assert from_list(merge_two_lists(to_list([1, 2, 4]), to_list([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert from_list(merge_two_lists(None, None)) == []
    assert from_list(merge_two_lists(None, to_list([0]))) == [0]
    # Best Time to Buy and Sell Stock
    assert max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert max_profit([7, 6, 4, 3, 1]) == 0
    # Valid Palindrome
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("race a car") is False
    assert is_palindrome(" ") is True
    # Invert Binary Tree: [4,2,7,1,3,6,9] -> [4,7,2,9,6,3,1]
    tree = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)),
                    TreeNode(7, TreeNode(6), TreeNode(9)))
    assert level_order(invert_tree(tree)) == [4, 7, 2, 9, 6, 3, 1]
    assert invert_tree(None) is None
    # Binary Search
    assert search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert search([-1, 0, 3, 5, 9, 12], 2) == -1
    # Flood Fill
    assert flood_fill([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
    assert flood_fill([[0, 0, 0], [0, 0, 0]], 0, 0, 0) == [[0, 0, 0], [0, 0, 0]]
    # Lowest Common Ancestor of a BST
    bst = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4, TreeNode(3), TreeNode(5))),
                   TreeNode(8, TreeNode(7), TreeNode(9)))
    assert lowest_common_ancestor(bst, TreeNode(2), TreeNode(8)).val == 6
    assert lowest_common_ancestor(bst, TreeNode(2), TreeNode(4)).val == 2
    # Balanced Binary Tree
    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert is_balanced(balanced) is True
    unbalanced = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4), TreeNode(4)), TreeNode(3)), TreeNode(2))
    assert is_balanced(unbalanced) is False
    assert is_balanced(None) is True
    assert contains_duplicate([1, 2, 3, 1]) is True
    assert contains_duplicate([1, 2, 3, 4]) is False
    assert is_anagram("anagram", "nagaram") is True
    assert is_anagram("rat", "car") is False
    assert two_sum_ii([2, 7, 11, 15], 9) == [1, 2]
    assert two_sum_ii([2, 3, 4], 6) == [1, 3]
    assert traffic_signal(0) == "Green"
    assert traffic_signal(30) == "Orange"
    assert traffic_signal(60) == "Red"
    assert traffic_signal(91) == "Invalid"
    assert max_sub_array([-2,1,-3,4,-1,2,1,-5,4]) == 6
    assert max_sub_array([5,4,-1,7,8]) == 23
    s = list("hello"); reverse_string(s); assert s == list("olleh")
    nums = [0,1,0,3,12]; move_zeroes(nums); assert nums == [1,3,12,0,0]
    assert single_number([4,1,2,1,2]) == 4
    assert topo_max_profit(2, [[0,1]], [2,3]) == 8
    assert KthDistinct().kthDistinct(["d","b","c","b","c","a"], 2) == "a"
    assert KthDistinct().kthDistinct(["aaa","aa","a"], 1) == "aaa"
    assert ProductExcept().productExceptSelf([1,2,3,4]) == [24,12,8,6]
    assert ProductExcept().productExceptSelf([-1,1,0,-3,3]) == [0,0,9,0,0]
    assert ClimbingStairs().climbStairs(2) == 2
    assert ClimbingStairs().climbStairs(3) == 3
    assert sorted(map(sorted, GroupAnagrams().groupAnagrams(["eat","tea","tan","ate","nat","bat"]))) == sorted(map(sorted, [["bat"],["nat","tan"],["ate","eat","tea"]]))
    assert RansomNote().canConstruct("aa", "aab") is True
    assert RansomNote().canConstruct("aa", "ab") is False
    assert StarGraph().findCenter([[1,2],[2,3],[4,2]]) == 2
    assert StarGraph().findCenter([[1,2],[5,1],[1,3],[1,4]]) == 1
    a = [1,2,3,0,0,0]; MergeSorted().merge(a, 3, [2,5,6], 3); assert a == [1,2,2,3,5,6]
    a = [1]; MergeSorted().merge(a, 1, [], 0); assert a == [1]
    assert MostWater().maxArea([1,8,6,2,5,4,8,3,7]) == 49
    assert MostWater().maxArea([1,1]) == 1
    assert sorted(ThreeSum().threeSum([-1,0,1,2,-1,-4])) == [[-1,-1,2],[-1,0,1]]
    assert ThreeSum().threeSum([0,1,1]) == []
    assert CommonPrefix().longestCommonPrefix(["flower","flow","flight"]) == "fl"
    assert CommonPrefix().longestCommonPrefix(["dog","racecar","car"]) == ""
    fbv_module.isBadVersion = lambda v: v >= 4
    assert fbv_module.Solution().firstBadVersion(5) == 4
    fbv_module.isBadVersion = lambda v: v >= 1
    assert fbv_module.Solution().firstBadVersion(1) == 1
    assert SearchRange().searchRange([5,7,7,8,8,10], 8) == [3,4]
    assert SearchRange().searchRange([5,7,7,8,8,10], 6) == [-1,-1]
    assert SearchRange().searchRange([], 0) == [-1,-1]
    assert TargetIndices().targetIndices([1,2,5,2,3], 2) == [1,2]
    assert TargetIndices().targetIndices([1,2,5,2,3], 4) == []
    assert LongestSubstring().lengthOfLongestSubstring("abcabcbb") == 3
    assert LongestSubstring().lengthOfLongestSubstring("bbbbb") == 1
    assert LongestSubstring().lengthOfLongestSubstring("pwwkew") == 3
    assert RomanToInt().romanToInt("III") == 3
    assert RomanToInt().romanToInt("LVIII") == 58
    assert RomanToInt().romanToInt("MCMXCIV") == 1994
    assert SecondLargestDigit().secondHighest("dfa12321afd") == 2
    assert SecondLargestDigit().secondHighest("abc1111") == -1
    assert SmallerNumbers().smallerNumbersThanCurrent([8,1,2,2,3]) == [4,0,1,1,3]
    assert SmallerNumbers().smallerNumbersThanCurrent([7,7,7,7]) == [0,0,0,0]
    assert MaximumUnits().maximumUnits([[1,3],[2,2],[3,1]], 4) == 8
    assert MaximumUnits().maximumUnits([[5,10],[2,5],[4,7],[3,9]], 10) == 91
    assert CountPoints().countPoints([[1,3],[3,3],[5,3],[2,2]], [[2,3,1],[4,3,1],[1,1,2]]) == [3,2,2]
    assert ChalkReplacer().chalkReplacer([5,1,5], 22) == 0
    assert ChalkReplacer().chalkReplacer([3,4,1,2], 25) == 1
    print("All local tests passed (39 problems).")


if __name__ == "__main__":
    run()
