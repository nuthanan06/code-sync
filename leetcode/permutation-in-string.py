class Solution(object):
    def checkInclusion(self, s1, s2):
        s1_dict = defaultdict(int)
        for char in s1:
            s1_dict[char] += 1
        
        left = 0
        s2_dict = defaultdict(int)

        for right, char in enumerate(s2):
            s2_dict[char] += 1
            while s1_dict[char] < s2_dict[char]:
                s2_dict[s2[left]] -= 1
                left += 1
            
            if s1_dict == s2_dict:
                return True
        
        return False