class Solution(object):
    def twoSum(self, numbers, target):
        left = 0
        right = len(numbers) - 1
        while left <= right:
            value = numbers[left] + numbers[right]
            if target == value: 
                return [left + 1, right + 1]
            elif target > value: 
                left += 1
            else:
                right -= 1