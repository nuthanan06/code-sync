class Solution(object):
    def maxProfit(self, prices):
        if len(prices) == 1:
            return 0

        maxProfit = 0
        left = 0
        right = 1
        while right < len(prices): 
            while prices[right] - prices[left] < 0: 
                left = right
            
            maxProfit = max(prices[right] - prices[left], maxProfit)
            right += 1
        
        return maxProfit