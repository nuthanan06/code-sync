class Solution(object):
    def trap(self, height):
        left_max = 0
        right_max = 0
        left = 0
        right = len(height) - 1
        trapped_water = 0

        while left < right: 
            if height[left] < height[right]: 
                left_max = max(height[left], left_max)
                trapped_water += left_max - height[left]
                left += 1

            else: 
                right_max = max(height[right], right_max)
                trapped_water += right_max - height[right]
                right -= 1

        
        return trapped_water