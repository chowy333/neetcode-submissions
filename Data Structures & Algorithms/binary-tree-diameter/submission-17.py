# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        diameter = 0

        def max_dfs(r):

            nonlocal diameter

            if not r:
                return 0

            left = max_dfs(r.left)
            right = max_dfs(r.right)

            diameter = max(diameter, left+right) 
        
            return 1 + max(left, right)
        
        max_dfs(root)

        return diameter

    