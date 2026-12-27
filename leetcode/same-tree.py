# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):

        self.balance = True
        def recurse(t1, t2):
            if not t1 and not t2:
                return
            
            if (not t1 and t2) or (not t2 and t1):
                self.balance = False
                return

            recurse(t1.left, t2.left)
            recurse(t1.right, t2.right)

            if t1.val != t2.val:
                self.balance = False
        
        recurse(p, q)
        return self.balance