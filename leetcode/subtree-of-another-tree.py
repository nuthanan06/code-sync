# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSubtree(self, root, subRoot):
        def compare(t1, t2):
            if not t1 and not t2:
                return True
            if not t1 or not t2:
                return False
            return (t1.val == t2.val
                    and compare(t1.left, t2.left)
                    and compare(t1.right, t2.right))

        def recurse(curr):
            if not curr:
                return False
            if compare(curr, subRoot):
                return True
            return recurse(curr.left) or recurse(curr.right)

        return recurse(root)