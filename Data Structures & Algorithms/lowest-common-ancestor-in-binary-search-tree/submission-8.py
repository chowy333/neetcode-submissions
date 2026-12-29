# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def lca(r):
        
            if not r or r == p or r == q:
                return r
            
            left = lca(r.left)
            right = lca(r.right)

            if left and right:
                return r

            return left or right

        
        return lca(root)
