class Solution(object):
    def largestRectangleArea(self, heights):
        heights = heights + [0]
        stack = []
        max_area = 0
        for idx, height in enumerate(heights): 
            while stack and heights[stack[-1]] > height:
                popped_idx = stack.pop()
                if stack: 
                    max_area = max(max_area, heights[popped_idx] * (idx - stack[-1] - 1))
                else:
                    max_area = max(max_area, heights[popped_idx] * (idx))

            
            stack.append(idx)
        
        
        return max_area