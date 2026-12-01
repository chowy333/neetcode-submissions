# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        
        def max_height(root):

            nonlocal res

            if not root:
                return 0
            
            left_m = max_height(root.left)
            right_m = max_height(root.right)

            res = max(res, left_m + right_m)

            return 1 + max(left_m, right_m)
        
        max_height(root)

        return res