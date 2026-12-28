# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution(object):
    def lowestCommonAncestor(self, root, p, q):
        lowest = min(p.val, q.val)
        highest = max(p.val, q.val)

        ancestor = root
        while ancestor.val < lowest or ancestor.val > highest: 
            if ancestor.val > lowest and ancestor.val > highest: 
                ancestor = ancestor.left
            elif ancestor.val < lowest and ancestor.val < highest:
                ancestor = ancestor.right
        
            
        return ancestor