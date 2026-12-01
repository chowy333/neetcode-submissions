# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0

        def max_height(r):
            if not r:
                return 0 

            nonlocal res    
            
            left_h = max_height(r.left)
            right_h = max_height(r.right)

            res = max(res, left_h + right_h)

            return 1 + max(left_h, right_h)
        
        max_height(root)
    
        return res