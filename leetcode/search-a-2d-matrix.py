class Solution(object):
    def searchMatrix(self, matrix, target):
        left = 0
        right = len(matrix) - 1

        while left < right: 
            mid = (left + right)//2 
            if matrix[mid][-1] < target: 
                left = mid + 1
            elif matrix[mid][-1] > target:
                right = mid
            else:
                return True
        
        array = matrix[left]
        left = 0
        right = len(array) - 1

        while left <= right: 
            mid = (left + right)//2 
            if array[mid] > target: 
                right = mid - 1
            elif array[mid] < target:
                left = mid + 1
            else:
                return True
        
        return False