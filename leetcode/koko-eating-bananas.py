class Solution(object):
    def minEatingSpeed(self, piles, h):

        def time_function(rate):
            return sum((p + rate - 1) // rate for p in piles)

        max_rate = max(piles)
        min_rate = 1

        while min_rate <= max_rate:
            mid = (min_rate + max_rate)//2
            time = time_function(mid)
            if time <= h:
                max_rate = mid - 1
            elif time > h:
                min_rate = mid + 1
        
        return min_rate