import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        heap = [-count for count in Counter(tasks).values()]
        heapq.heapify(heap)

        cooldown = deque()
        time = 0

        while heap or cooldown:
            time += 1

            if heap:
                remaining = heapq.heappop(heap) + 1
                if remaining < 0:
                    cooldown.append((remaining, time + n))

            if cooldown and cooldown[0][1] == time:
                heapq.heappush(heap, cooldown.popleft()[0])

        return time