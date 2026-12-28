# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def kthSmallest(self, root, k):
        self.counter = 0
        self.index = 0
        self.bool = True
        def recurse(root): 
            if not root or not self.bool:
                return
            if root.left:
                recurse(root.left)
            
            self.counter += 1

            if self.counter == k: 
                self.index = root.val
                self.bool = False
            
            recurse(root.right)
        
        recurse(root)
        return self.index