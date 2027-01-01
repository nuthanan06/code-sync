import heapq

class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        distance_heap = []
        for x, y in points:
            distance_heap.append((x**2 + y**2, [x, y]))

        heapq.heapify(distance_heap)
        point_list = []
        for _ in range(k): 
            element = heapq.heappop(distance_heap)
            point_list.append(element[1])
        
        return point_list