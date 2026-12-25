class Solution(object):
    def lengthOfLongestSubstring(self, s):
        if len(s) == 0: 
            return 0 
        
        left = 0 
        right = 0
        max_str = 1

        char_dict = defaultdict(int)
        while right < len(s):
            
            while char_dict[s[right]] == 1: 
                char_dict[s[left]] -= 1
                left += 1
            
            max_str = max(right - left + 1, max_str)
            char_dict[s[right]] += 1
            right += 1 
        
        return max_str