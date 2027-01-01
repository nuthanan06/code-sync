class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:

        heapq.heapify_max(stones)
        while len(stones) > 1: 
            stone1 = heapq.heappop_max(stones)
            stone2 = heapq.heappop_max(stones)
            result = stone1 - stone2
            heapq.heappush_max(stones, result)
        
        return stones[0]