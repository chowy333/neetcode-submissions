# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left_max = self.max_height(root.left)
        right_max = self.max_height(root.right)

        left_dim = self.diameterOfBinaryTree(root.left)
        right_dim = self.diameterOfBinaryTree(root.right)
    

        return max(left_dim, right_dim, left_max + right_max)

    
    def max_height(self, r):
        if not r:
            return 0
        
        left_m = self.max_height(r.left)
        right_m = self.max_height(r.right)

        return 1 + max(left_m, right_m)