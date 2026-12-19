#
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0

        for i in range(len(prices)):
            curPrice = prices[i]
            for j in range(i + 1, len(prices)):
                profit = max(profit, prices[j] - curPrice)

        return profit


##okay this is the 0(n*2)
class Sol:
    def maxProf(self, price: list[int]) -> int:
        good = 0
        min_price = float("inf")

        for i in len(price):
            if i < min_price:
                min_price = i
            else:
                good = max(good, i - min_price)

        return good
