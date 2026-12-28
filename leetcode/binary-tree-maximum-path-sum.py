# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def maxPathSum(self, root):
        self.max_amt = float("-inf")
        def recurse(root): 
            if not root:
                return 0

            left = max(recurse(root.left), 0)
            right = max(recurse(root.right), 0)

            self.max_amt = max(self.max_amt, root.val + left + right)
            return root.val + max(left, right)
        
        recurse(root)
        return self.max_amt