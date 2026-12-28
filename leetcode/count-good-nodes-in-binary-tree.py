# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def goodNodes(self, root):
        self.counter = 0
        def recurse(root, max_val):
            if not root:
                return

            if max_val <= root.val: 
                self.counter += 1
                max_val = root.val

            recurse(root.left, max_val)
            recurse(root.right, max_val)
        
        recurse(root, float("-inf"))
        return self.counter