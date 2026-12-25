class Solution(object):
    def maxSlidingWindow(self, nums, k):
        result = []
        queue = deque()

        for index, num in enumerate(nums):
            while queue and queue[-1][0] < num:
                queue.pop()
            queue.append((num, index))

            if queue[0][1] == index - k:
                queue.popleft()

            if index >= k - 1:
                result.append(queue[0][0])

        return result