"""1710. Maximum Units on a Truck (Easy)

Approach: greedy, take boxes with most units first.
Time: O(n log n)  Space: O(1)
"""


class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x: x[1], reverse=True)
        total = 0
        for count, units in boxTypes:
            take = min(count, truckSize)
            total += take * units
            truckSize -= take
        return total
