class Solution(object):
    def threeSum(self, nums):
        values = set()
        nums.sort()

        for fixed_idx in range(len(nums) - 2): 
            left = fixed_idx + 1
            right = len(nums) - 1
            fixed = nums[fixed_idx]
            if fixed > 0: 
                break

            if (fixed_idx > 0 and fixed == nums[fixed_idx - 1]): 
                continue


            while left < right: 
                summ = nums[left] + nums[right] + fixed
                if summ == 0: 
                    values.add((fixed, nums[left], nums[right]))
                    left += 1
                    right -= 1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                elif summ < 0:
                    left += 1
                else:
                    right -= 1
        
        return list(values)