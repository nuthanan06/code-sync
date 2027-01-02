import heapq

class MedianFinder:

    def __init__(self):
        self.min_heap_left = []
        self.max_heap_right = []
        
    def addNum(self, num: int) -> None:
        if len(self.min_heap_left) == len(self.max_heap_right): 
            if len(self.max_heap_right) == 0:
                heapq.heappush_max(self.max_heap_right, num)
            
            # case #1: if val is less than the right max heap
            # case #2: in between the left and the right, remove element on first half 
            elif num <= self.min_heap_left[0]:
                heapq.heappush_max(self.max_heap_right, num)
            
            #case #3: the val is greater than the right number
            else: 
                val = heapq.heappop(self.min_heap_left)
                heapq.heappush_max(self.max_heap_right, val)
                heapq.heappush(self.min_heap_left, num)

        elif len(self.min_heap_left) < len(self.max_heap_right): 
            # case #1: if val is less than the right max heap
            if self.max_heap_right[0] >= num: 
                val = heapq.heappop_max(self.max_heap_right)
                heapq.heappush(self.min_heap_left, val)
                heapq.heappush_max(self.max_heap_right, num)

            # case #2: in between the left and the right, remove element on first half 
            else:
                heapq.heappush(self.min_heap_left, num)

            

    def findMedian(self) -> float:
        if len(self.min_heap_left) == len(self.max_heap_right):
            return float(self.min_heap_left[0] + self.max_heap_right[0])/2
        else:
            return self.max_heap_right[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()