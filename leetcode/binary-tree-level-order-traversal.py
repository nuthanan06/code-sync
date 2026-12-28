# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution(object):
    def levelOrder(self, root):
        if not root: 
            return []
        complete = deque([root])
        pending = []
        full_list = [[root.val]]

        while complete: 
            complete_root = complete.popleft()
            if complete_root.left:
                pending.append(complete_root.left)      
            if complete_root.right:
                pending.append(complete_root.right)

            if len(complete) == 0 and len(pending) != 0:
                full_list.append([x.val for x in pending])
                complete = deque(pending)
                pending = []
        
        return full_list