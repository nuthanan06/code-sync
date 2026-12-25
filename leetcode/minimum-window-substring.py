class Solution(object):
    def minWindow(self, s, t):
        char_dict = defaultdict(int)
        for char in t:
            char_dict[char] += 1

        left = 0
        best_len = float('inf')

        for right, char in enumerate(s): 

            if char in char_dict: 
                char_dict[char] -= 1
            
            while min(char_dict.values()) <= 0 and max(char_dict.values()) == 0:
                if s[left] in char_dict:
                    char_dict[s[left]] += 1

                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    index = [left, right]
                left += 1
        
        if best_len == float('inf'):
            return ""
        return s[index[0]:index[1]+1]