import heapq
class KthLargest(object):

    def __init__(self, k, nums):
        self.k = k
        self.grades = nums
        heapq.heapify(self.grades)
        for _ in range(len(nums) - k): 
            heapq.heappop(self.grades)
        

    def add(self, val):
        if len(self.grades) < self.k: 
            heapq.heappush(self.grades, val)
        elif val >= self.grades[0]:
            heapq.heappop(self.grades)
            heapq.heappush(self.grades, val)
        return self.grades[0]
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)