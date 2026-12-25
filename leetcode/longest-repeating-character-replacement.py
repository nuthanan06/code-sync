class Solution(object):
    def characterReplacement(self, s, k):            
        longest_string = 0
        left = 0
        char_counter = defaultdict(int)

        for right, char in enumerate(s): 
            char_counter[char] += 1
            max_count = max(char_counter.values())

            while (right - left + 1) - max_count > k:
                char_counter[s[left]] -= 1
                left += 1
            
            longest_string = max(longest_string, right - left + 1)
        
        return longest_string