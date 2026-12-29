# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        res = True

        def dfs(r1, r2):
            nonlocal res

            if not r1 and not r2:
                return 
            
            if (not r1 and r2) or (r1 and not r2) or (r1.val != r2.val):
                res = False
                return 

            dfs(r1.left, r2.left)
            dfs(r1.right, r2.right)
            
        dfs(p, q)
        return res
        
        
        
        
        
        
        
        
        
        




        #res = True
#
        #def dfs(tree1, tree2):
        #    nonlocal res
#
        #    if not tree1 and not tree2:
        #        return
        #    
        #    if (not tree1 and tree2) or (tree1 and not tree2):
        #        res = False
        #        return
        #    else:
        #        if tree1.val != tree2.val:
        #            res = False
        #            return
        #    
        #    dfs(tree1.left, tree2.left)
        #    dfs(tree1.right, tree2.right)
#
        #dfs(p,q)
        #return res
    


       



