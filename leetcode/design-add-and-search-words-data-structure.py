class Node:

    def __init__(self): 
        self.map = {}
        self.flag = False

class WordDictionary(object):

    def __init__(self):
        self.root = Node() 

    def addWord(self, word):
        node = self.root
        for char in word: 
            if char not in node.map: 
                node.map[char] = Node()
            
            node = node.map[char]
        
        node.flag = True
        

    def search(self, word):
        node = self.root
        def recurse(node, index):
            if index == len(word):
                return node.flag

            character = word[index]

            if character == ".":
                for value in node.map.values():
                    if recurse(value, index + 1):
                        return True
                return False
            
            if character not in node.map: 
                return False
            
            return recurse(node.map[character], index + 1)
        
        return recurse(node, 0)
        



# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)