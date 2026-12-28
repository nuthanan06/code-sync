# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def rightSideView(self, root):
        if not root:
            return []
        complete = deque([root])
        pending = []
        seen = [root.val]

        while len(complete) != 0: 
            complete_node = complete.popleft()
            if complete_node.left:
                pending.append(complete_node.left)
            if complete_node.right: 
                pending.append(complete_node.right)

            if len(complete) == 0 and len(pending) != 0:
                complete = deque(pending)
                seen.append(pending[-1].val)
                pending = []
            
        return seen