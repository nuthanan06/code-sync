class Solution(object):
    def groupAnagrams(self, strs):
        strings = defaultdict(list)

        for string in strs: 
            key = sorted(string)
            strings["".join(key)].append(string)
        
        return strings.values()