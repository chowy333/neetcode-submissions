# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        if not root:
            return 0
        def dfs(r, maximum):

            if not r:
                return 0 

            if r.val >= maximum:
                maximum = r.val
                res = 1
            else:
                res = 0

            res += dfs(r.left, maximum)
            res += dfs(r.right, maximum)

            return res
        
        return dfs(root, root.val)
        