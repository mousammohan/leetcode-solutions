"""167. Two Sum II - Input Array Is Sorted (Medium)

Approach: Two pointers from both ends of the sorted array.
Time: O(n)  Space: O(1)
"""


def two_sum(numbers, target):
    left = 0
    right = len(numbers) - 1
    # move pointers from both ends
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        elif total < target:
            left += 1
        else:
            right -= 1
    return []
