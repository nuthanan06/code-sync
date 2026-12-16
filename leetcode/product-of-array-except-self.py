class Solution(object):
    def productExceptSelf(self, nums):
        prefix = 1
        answer = len(nums) * [1]
        
        for num in range(len(nums)): 
            answer[num] *= prefix
            prefix *= nums[num]
        
        suffix = 1
        for num in range(len(nums) - 1, -1, -1):
            answer[num] *= suffix
            suffix *= nums[num]
        
        return answer