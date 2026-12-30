# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
            5
           / \
         3     7 
        / \   /  
       2   4  6  
 """

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        cnt = 0
        ans = 0
        def dfs(r):
            nonlocal cnt, ans
            if not r:
                return
            
            dfs(r.left)
            cnt +=1
            if cnt == k:
                ans = r.val
            dfs(r.right)
        dfs(root)
        return ans
        
