class Solution(object):
    def maxArea(self, height):
        max_value = 0 
        left = 0
        right = len(height) - 1

        while left < right: 
            value = min(height[left], height[right]) 
            max_value = max(value*(right - left), max_value)

            if height[left] < height[right]: 
                left += 1
            else:
                right -= 1
        
        return max_value