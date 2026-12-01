# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        if not subRoot:
            return True

        ans = False

        def dfs(r, subR):
            nonlocal ans

            if not r or ans:
                return
            
            if r.val == subR.val:
                ans = self.same_tree(r, subR)
            
            dfs(r.left, subR)
            dfs(r.right, subR)

        dfs(root, subRoot)
        return ans 

    def same_tree(self, tree1, tree2):
        res = True

        def dfs(tree1, tree2):
            
            nonlocal res

            if not tree1 and not tree2:
                return
            
            if (not tree1 and tree2) or (tree1 and not tree2):
                res = False
                return
            
            if tree1.val != tree2.val:
                res = False
                return
            
            dfs(tree1.left, tree2.left)
            dfs(tree1.right, tree2.right)

        dfs(tree1, tree2)
        return res
    
