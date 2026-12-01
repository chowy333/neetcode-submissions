# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        def dfs_h(root):
            if root is None: 
                return 0
            return 1 + max(dfs_h(root.left), dfs_h(root.right))

        left_h = dfs_h(root.left)
        right_h = dfs_h(root.right)

        if abs(left_h-right_h) > 1:
            return False

        return (self.isBalanced(root.left) and self.isBalanced(root.right))