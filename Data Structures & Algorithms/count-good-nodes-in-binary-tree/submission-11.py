# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 0
    
        def dfs(r, m):
            nonlocal ans
            
            if not r:
                return 
            
            if r.val >= m:
                ans += 1
                m = r.val
           
            dfs(r.left, m)
            dfs(r.right, m)
        
        dfs(root, root.val)
        return ans





"""
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 1
        global_root = root.val
        
        def dfs(r):
            nonlocal ans
            nonlocal global_root

            if not r:
                return 
            
            if r.left:
                if r.left.val >= r.val and r.left.val >= global_root:
                    ans += 1
            if r.right:
                if r.right.val >= r.val and r.right.val >= global_root:
                    ans += 1

            dfs(r.left)
            dfs(r.right)
        
        dfs(root)
        return ans
"""