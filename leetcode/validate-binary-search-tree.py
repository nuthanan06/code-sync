class Solution(object):
    def isValidBST(self, root):
        def recurse(node, low, high):
            if not node:
                return True

            if not (low < node.val < high):
                return False

            return (recurse(node.left, low, node.val)
                    and recurse(node.right, node.val, high))

        return recurse(root, float("-inf"), float("inf"))