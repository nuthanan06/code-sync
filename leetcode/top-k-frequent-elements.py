class Solution(object):
    def topKFrequent(self, nums, k):
        freq_dict = defaultdict(int)

        for num in nums: 
            freq_dict[num] += 1
        
        freq_dict = freq_dict.items()
        freq_dict.sort(key=lambda x: -x[1])
        freq_dict = dict(freq_dict[:k])

        return freq_dict.keys()