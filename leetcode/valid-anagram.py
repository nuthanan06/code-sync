class Solution(object):
    def isAnagram(self, s, t):
        s_freq = defaultdict(int)
        t_freq = defaultdict(int)
        if len(s) != len(t): 
            return False

        for s_char in s: 
            s_freq[s_char] += 1
        
        for t_char in t: 
            t_freq[t_char] += 1
        
        return t_freq == s_freq