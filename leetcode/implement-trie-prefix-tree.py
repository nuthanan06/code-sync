from collections import defaultdict

class Node: 
    def __init__(self, char = None, flag = False):
        self.char = char
        self.map = defaultdict(lambda: None)
        self.flag = flag


class Trie(object):

    def __init__(self):
        self.head = Node()

    def insert(self, word):
        node = self.head
        for char in word:
            if not node.map[char]:
                node.map[char] = Node(char)
            node = node.map[char]
        node.flag = True

    def search(self, word):
        node = self.head
        for char in word: 
            if not node.map[char]:
                return False
            
            node = node.map[char]
        
        if node.flag:
            return True
        else:
            return False
            


    def startsWith(self, prefix):
        node = self.head
        for char in prefix: 
            if not node.map[char]:
                return False
            
            node = node.map[char]
        
        return True
        


# Your Trie object will be instantiated and called as such:
# obj = Trie()
# obj.insert(word)
# param_2 = obj.search(word)
# param_3 = obj.startsWith(prefix)