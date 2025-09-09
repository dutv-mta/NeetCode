from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Left is buy day
        left = 0
        # Right is shell day
        right = 1
        max_profit = 0
        while right < len(prices):
            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                max_profit = max(max_profit, profit)
            else:
                left = right

            right += 1

        print(max_profit)


prices = [10,8,7,5,2]
solution = Solution()
solution.maxProfit(prices)

