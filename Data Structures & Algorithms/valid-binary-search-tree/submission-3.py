# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node, l_b, r_b):
            if not node:
                return True
            
            if not (node.val > l_b and node.val < r_b):
                return False
        
            return (dfs(node.left, l_b, node.val) and dfs(node.right, node.val, r_b))
        
        return dfs(root, float("-inf"), float("inf"))