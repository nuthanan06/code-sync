class Solution(object):
    def twoSum(self, nums, target):
        seen = []
        for x in range(len(nums)): 
            if target - nums[x] in seen: 
                return x, seen.index(target - nums[x])
            seen.append(nums[x])