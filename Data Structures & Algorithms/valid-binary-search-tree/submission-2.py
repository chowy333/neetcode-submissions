# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(r, l_b, r_b):
            if not r:
                return True

            if not (r.val > l_b and r.val < r_b):
                return False
            
            return (dfs(r.left, l_b, r.val) and 
                    dfs(r.right, r.val, r_b))

        return dfs(root, float("-inf"), float("inf") )
