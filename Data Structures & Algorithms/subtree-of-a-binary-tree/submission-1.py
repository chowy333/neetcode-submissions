# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        if not subRoot:
            return True

        if not root:
            return False

        if not root and not subRoot:
            return True

        q = deque()
        q.append(root)
        
        while q:
            r = q.popleft()
            if r.val == subRoot.val:
                if self.check_same(r, subRoot):
                    return True
            if r.left:
                q.append(r.left)
            
            if r.right:
                q.append(r.right)
        return False
        #find the root of subtree 

        #check same
    def check_same(self, root1, root2):

        def dfs(root1, root2):
            if not root1 and not root2:
                return True
            
            if not root1 or not root2:
                return False

            if root1.val != root2.val:
                return False
            
            left = dfs(root1.left, root2.left)
            right = dfs(root1.right, root2.right)

            return left and right

        return dfs(root1, root2)