# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def buildTree(self, preorder, inorder):
        def recurse(index, inorder_array): 
            if index >= len(preorder) or not inorder_array: 
                return
            val = preorder[index]   
            node = TreeNode(val)

            idx_val = inorder_array.index(val)
            node.left = recurse(index + 1, inorder_array[0: idx_val])
            node.right = recurse(index + 1 + idx_val, inorder_array[idx_val+1:len(inorder_array)])

            return node
        
        return recurse(0, inorder)