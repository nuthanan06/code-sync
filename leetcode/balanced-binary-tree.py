# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        self.height_balance = True
        def recurse(root):
            if not root: 
                return 0 

            left = recurse(root.left)
            right = recurse(root.right)

            if abs(left - right) > 1:
                self.height_balance = False
            
            return max(left, right) + 1
        
        recurse(root)
        return self.height_balance