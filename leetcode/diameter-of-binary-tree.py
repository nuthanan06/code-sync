class Solution(object):
    def diameterOfBinaryTree(self, root):
        self.max_path = 0

        def recurse(node):
            if not node:
                return -1

            left = recurse(node.left)
            right = recurse(node.right)

            self.max_path = max(self.max_path, left + right + 2)
            return max(left, right) + 1                      

        recurse(root)
        return self.max_path