class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        L = 0
        profit = 0

        for R in range(len(prices)):
            if prices[R] < prices[L]:
                while prices[L] > prices[R]:
                    L += 1
            
            profit = max(profit, (prices[R] - prices[L]))
                
        return profit


