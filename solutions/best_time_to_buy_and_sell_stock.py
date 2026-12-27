"""121. Best Time to Buy and Sell Stock (Easy)

Approach: Track the lowest price seen so far; the best profit
for selling today is price - min_price. Keep the maximum.
Time: O(n)  Space: O(1)
"""


def max_profit(prices):
    min_price = float("inf")
    best = 0
    for price in prices:
        min_price = min(min_price, price)
        best = max(best, price - min_price)
    return best
