# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        ans = True

        def dfs(r, low, high):
            nonlocal ans

            if not r: 
                return
            
            if not low < r.val < high:
                ans = False
                return

            dfs(r.left, low, r.val)
            dfs(r.right, r.val, high)

        dfs(root, float("-inf"), float("inf"))
        return ans