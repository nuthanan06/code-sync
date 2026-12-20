class Solution(object):
    def dailyTemperatures(self, temperatures):
        answer = [0] * len(temperatures)
        stack = []

        for idx in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[idx]:
                pop_idx = stack.pop()
                answer[pop_idx] = idx - pop_idx
            
            stack.append(idx)
        
        return answer