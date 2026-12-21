class TimeMap(object):

    def __init__(self):
        self.dictionary = defaultdict(list)

    def set(self, key, value, timestamp):
        
        self.dictionary[key].append((value, timestamp))
        
    def get(self, key, timestamp):
        arrayList = self.dictionary[key]
        left = 0
        right = len(arrayList) - 1
        
        while left <= right: 
            mid = (left + right) // 2
            if arrayList[mid][1] == timestamp: 
                return arrayList[mid][0]
            elif arrayList[mid][1] < timestamp: 
                left = mid + 1
            else:
                right = mid - 1
        
        return arrayList[right][0] if right >= 0 else ""

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)