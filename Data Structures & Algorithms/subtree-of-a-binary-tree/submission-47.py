# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        ans = False

        def dfs(r, subR):
            
            nonlocal ans

            if not r and subR:
                return

            if r and not subR:
                ans = True
                return
            
            if r.val == subR.val and self.isSameTree(r, subR):
                ans = True
                return 
                
            dfs(r.left, subR)
            dfs(r.right, subR)    


        dfs(root, subRoot)
        return ans

    def isSameTree(self, p, q):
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

























        ans = False

        def dfs(r, subR):
            
            nonlocal ans

            if not subR:
                ans = True

            if not r and subR:
                return
            
            if r and subR and self.sametree(r, subR):
                ans = True
                return

            dfs(r.left, subR)
            dfs(r.right, subR)

        dfs(root, subRoot)
        return ans

    def sametree(self, tree1, tree2):
        res = True

        def dfs(t1, t2):
            
            nonlocal res

            if not t1 and not t2:
                return
            if (not t1 and t2) or (t1 and not t2):
                res = False
                return
            
            if t1 and t2:
                if t1.val != t2.val:
                    res = False
                    return
            
            dfs(t1.left, t2.left)
            dfs(t1.right, t2.right)

        dfs(tree1, tree2)

        return res
        

       
    
